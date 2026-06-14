"""Profile capability — builds and updates a student learning profile.

Two modes:
1. Cold start (no existing profile OR user says "重新构建"):
   - 3-round ask_user agentic loop for structured Q&A
   - ProfileExtractor extracts 6-dimension JSON from Q&A records
   - Full write to L3 Memory

2. Update (existing profile):
   - 1-round ask_user to confirm or specify what to update
   - Targeted extraction for the requested dimension
   - Incremental merge with existing profile

Implicit background extraction is handled separately by the
turn_runtime hook, not by this capability.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from skat.capabilities._shared import emit_capability_result
from skat.capabilities.request_contracts import get_capability_request_schema
from skat.core.agentic import (
    LabelProtocol,
    LLMClientConfig,
    UsageTracker,
    build_openai_client,
    can_use_native_tool_calling,
    run_agentic_loop,
)
from skat.core.capability_protocol import BaseCapability, CapabilityManifest
from skat.core.context import UnifiedContext
from skat.core.stream import StreamEvent, StreamEventType
from skat.core.stream_bus import StreamBus
from skat.runtime.registry.tool_registry import get_tool_registry
from skat.services.llm import get_llm_config

logger = logging.getLogger(__name__)

# Profile agentic loop protocol: THINK / TOOL / FINISH
# Same pattern as Research Pipeline's rephrase phase
_PROTOCOL_PROFILE = LabelProtocol(
    allowed=("THINK", "TOOL", "FINISH"),
    terminal=frozenset({"FINISH"}),
    intermediate=frozenset({"THINK"}),
    final=frozenset({"FINISH"}),
    tool_label="TOOL",
)

MAX_ROUNDS = 3
MAX_ITERATIONS = 10


class ProfileCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="profile",
        description="通过对话构建和更新学生学习画像（≥6 维度）。",
        stages=["analyzing", "asking", "extracting", "updating"],
        tools_used=["ask_user"],
        cli_aliases=["profile"],
        request_schema=get_capability_request_schema("profile"),
    )

    async def run(self, context: UnifiedContext, stream: StreamBus) -> None:
        from skat.services.memory import get_memory_store

        usage = UsageTracker()

        # Read current profile
        store = get_memory_store()
        current_profile_raw = store.read_raw("L3", "profile")
        has_profile = bool(current_profile_raw.strip())

        # Check if form config is provided (from right-side panel)
        form_config = context.config_overrides if context.config_overrides else None
        if form_config and isinstance(form_config, dict) and form_config.get("grade"):
            # Form-based mode: user filled the right-side panel
            await self._form_based_mode(
                context, stream, store, form_config, current_profile_raw, usage
            )
            return

        # Legacy ask_user mode
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="analyzing",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "running",
                "message": "已有画像" if has_profile else "首次构建画像",
            }),
        ))

        # Check if ask_user tool is available
        registry = get_tool_registry()
        if not registry.get("ask_user"):
            # Fallback: no ask_user, use simple extraction
            await self._simple_extraction(
                context, stream, store, current_profile_raw, usage
            )
            return

        # Build LLM client
        llm_config = get_llm_config()
        binding = getattr(llm_config, "binding", None) or "openai"
        model = getattr(llm_config, "model", None)
        client_config = LLMClientConfig(
            binding=binding,
            model=model,
            api_key=getattr(llm_config, "api_key", None),
            base_url=getattr(llm_config, "base_url", None),
        )
        client = build_openai_client(client_config)

        tool_schemas = (
            registry.build_openai_schemas(["ask_user"])
            if can_use_native_tool_calling(binding=binding, model=model)
            else None
        )

        if has_profile:
            # Mode B: confirm/update existing profile
            await self._update_mode(
                context, stream, store, current_profile_raw,
                client, client_config, tool_schemas, binding, model, usage,
            )
        else:
            # Mode A: cold start
            await self._cold_start_mode(
                context, stream, store,
                client, client_config, tool_schemas, binding, model, usage,
            )

    # ------------------------------------------------------------------
    # Mode A: Cold start — 3-round ask_user + structured extraction
    # ------------------------------------------------------------------

    async def _cold_start_mode(
        self, context, stream, store,
        client, client_config, tool_schemas, binding, model, usage,
    ):
        """Full cold start with 3 rounds of ask_user."""
        from skat.agents.profile.extractor import ProfileExtractor
        from skat.agents.profile.loop_host import ProfileLoopHost

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="asking",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "running",
                "message": "正在通过问答构建画像...",
            }),
        ))

        # System prompt for the ask_user loop
        system_prompt = self._build_cold_start_prompt()
        user_prompt = "请开始构建学生画像。通过 ask_user 工具向学生提问，最多 3 轮。"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        host = ProfileLoopHost(
            stream=stream,
            context=context,
            client=client,
            max_rounds=MAX_ROUNDS,
        )

        try:
            outcome = await run_agentic_loop(
                initial_messages=messages,
                protocol=_PROTOCOL_PROFILE,
                client=client,
                model=model,
                completion_kwargs={"temperature": 0.3, "max_tokens": 2000},
                binding=binding,
                tool_schemas=tool_schemas,
                stream=stream,
                source="profile",
                stage="asking",
                max_iterations=MAX_ITERATIONS,
                host=host,
                usage=usage,
                stream_body_live=False,
                eager_sub_trace=False,
            )
        except Exception as exc:
            logger.warning("Profile ask_user loop failed: %s", exc)
            await stream.error(f"画像构建失败: {exc}", source="profile")
            return

        # Collect Q&A records from the loop
        qa_records = host.format_qa_records()

        if not qa_records:
            await stream.error("未能收集到问答信息，请重试。", source="profile")
            return

        # Extract structured profile from Q&A
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="extracting",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "running",
                "message": "正在从问答中提取画像...",
            }),
        ))

        extractor = ProfileExtractor(language=context.language)
        profile = await extractor.extract_from_qa(qa_records=qa_records, usage=usage)

        # Persist
        await self._persist_profile(stream, store, profile, usage)

    # ------------------------------------------------------------------
    # Mode B: Update — confirm or modify existing profile
    # ------------------------------------------------------------------

    async def _update_mode(
        self, context, stream, store, current_profile_raw,
        client, client_config, tool_schemas, binding, model, usage,
    ):
        """Confirm or update existing profile with 1-2 rounds."""
        from skat.agents.profile.loop_host import ProfileLoopHost

        # Show current profile summary
        profile_summary = self._parse_profile_summary(current_profile_raw)
        await stream.content(
            f"📊 **你当前的学习画像：**\n\n{profile_summary}\n\n",
            source="profile",
        )

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="asking",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "running",
                "message": "确认画像...",
            }),
        ))

        system_prompt = self._build_update_prompt(current_profile_raw)
        user_prompt = "请确认学生是否需要修改画像。通过 ask_user 工具询问。"

        messages = [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt},
        ]

        host = ProfileLoopHost(
            stream=stream,
            context=context,
            client=client,
            max_rounds=2,  # Update mode: fewer rounds
        )

        try:
            outcome = await run_agentic_loop(
                initial_messages=messages,
                protocol=_PROTOCOL_PROFILE,
                client=client,
                model=model,
                completion_kwargs={"temperature": 0.3, "max_tokens": 2000},
                binding=binding,
                tool_schemas=tool_schemas,
                stream=stream,
                source="profile",
                stage="asking",
                max_iterations=MAX_ITERATIONS,
                host=host,
                usage=usage,
                stream_body_live=False,
                eager_sub_trace=False,
            )
        except Exception as exc:
            logger.warning("Profile update loop failed: %s", exc)
            await stream.error(f"画像更新失败: {exc}", source="profile")
            return

        # Check if user said "looks fine" (no changes needed)
        final_text = outcome.final_text if outcome else ""
        if self._user_confirmed_no_change(final_text, host):
            await stream.content("✅ 画像确认无变更。\n", source="profile")
            await emit_capability_result(
                stream,
                {"response": "画像确认无变更。", "profile": None},
                source="profile",
                usage=usage,
            )
            return

        # Extract updates from Q&A
        qa_records = host.format_qa_records()
        if qa_records:
            from skat.agents.profile.extractor import ProfileExtractor

            extractor = ProfileExtractor(language=context.language)

            # Determine which dimension to update
            if self._is_full_rebuild(final_text, host):
                # User said "重新构建" → full cold start
                profile = await extractor.extract_from_qa(
                    qa_records=qa_records, usage=usage
                )
            else:
                # Incremental update
                delta = await extractor.extract_incremental(
                    current_profile=current_profile_raw,
                    recent_conversations=qa_records,
                    usage=usage,
                )
                profile = self._merge_profile(current_profile_raw, delta)

            await self._persist_profile(stream, store, profile, usage)
        else:
            await stream.content("✅ 画像无变更。\n", source="profile")
            await emit_capability_result(
                stream,
                {"response": "画像无变更。", "profile": None},
                source="profile",
                usage=usage,
            )

    # ------------------------------------------------------------------
    # Form-based mode (from right-side panel)
    # ------------------------------------------------------------------

    async def _form_based_mode(
        self, context, stream, store, form_config, current_profile_raw, usage
    ):
        """Build profile from form data submitted via right-side panel.

        Reliable, single-shot flow (never blocks on ask_user):
        1. Convert the form to a 6-dimension profile and persist it.
        2. Ask the LLM for a warm "初步了解" intro + 2-3 follow-up questions.
        3. Reply with intro + a Markdown profile table + the questions.
        The LLM step degrades gracefully to a deterministic narrative.
        """
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="extracting",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "running",
                "message": "正在分析你的画像...",
            }),
        ))

        # 1. Deterministic profile (source of truth for storage + radar)
        profile = _form_config_to_profile(form_config)
        profile_md = _profile_to_markdown(profile)
        await store.overwrite_doc("L3", "profile", profile_md)

        # 2. Friendly narrative: LLM intro + questions, table assembled by us
        response_text = await _build_form_narrative(form_config, profile)

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="updating",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "completed",
                "message": "画像已生成",
            }),
        ))

        await emit_capability_result(
            stream,
            {"response": response_text, "profile": profile},
            source="profile",
            usage=usage,
        )

    # ------------------------------------------------------------------
    # Simple extraction fallback (no ask_user available)
    # ------------------------------------------------------------------

    async def _simple_extraction(
        self, context, stream, store, current_profile_raw, usage
    ):
        """Fallback when ask_user tool is not available."""
        from skat.agents.profile.extractor import ProfileExtractor

        extractor = ProfileExtractor(language=context.language)
        profile = await extractor.extract_from_qa(
            qa_records=context.user_message,
            usage=usage,
        )
        await self._persist_profile(stream, store, profile, usage)

    # ------------------------------------------------------------------
    # Persistence
    # ------------------------------------------------------------------

    async def _persist_profile(self, stream, store, profile, usage):
        """Write profile to L3 Memory and emit result."""
        profile_md = _profile_to_markdown(profile)
        await store.overwrite_doc("L3", "profile", profile_md)

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="profile",
            stage="updating",
            content=json.dumps({
                "agent": "ProfileAgent",
                "status": "completed",
                "message": "画像已更新",
            }),
        ))

        response_text = _format_profile_summary(profile)
        await emit_capability_result(
            stream,
            {"response": response_text, "profile": profile},
            source="profile",
            usage=usage,
        )

    # ------------------------------------------------------------------
    # Prompt builders
    # ------------------------------------------------------------------

    def _build_cold_start_prompt(self) -> str:
        return """你是 Skat 的 AI 学习导师。你的任务是通过友好的对话了解学生，构建学习画像。

规则：
1. 通过 ask_user 工具向学生提问，每次最多 3 个问题
2. 最多 3 轮问答，不要问太多
3. 问题要有选项（options），方便学生快速选择
4. 语气亲切自然，像朋友聊天

第 1 轮：基础背景与规划
- 年级（大一/大二/大三/大四/研究生）
- 专业方向（计算机/软件工程/人工智能/电子信息/数学/其他）
- 未来打算（考研/就业/出国/还不确定）

第 2 轮：能力与风格（根据第 1 轮结果动态调整）
- 成绩排名（前10%/前30%/中等/逆袭中）
- 学习方式（看视频/读文档/写代码实践/混合型）
- 如果学生选考研，追问目标院校

第 3 轮：技能与薄弱点
- 已掌握的编程语言（选项 + 自由输入）
- 目前觉得薄弱的科目（选项）

完成所有轮次后，输出 FINISH 并总结学生画像要点。"""

    def _build_update_prompt(self, current_profile: str) -> str:
        return f"""你是 Skat 的 AI 学习导师。学生已有画像，需要确认或修改。

当前画像：
{current_profile}

规则：
1. 通过 ask_user 工具询问学生是否需要修改
2. 提供选项："看起来没问题" / "更新目标" / "更新薄弱点" / "重新构建"
3. 如果学生选"看起来没问题"，直接 FINISH
4. 如果学生选其他选项，针对性地追问 1 轮
5. 完成后 FINISH 总结变更"""

    # ------------------------------------------------------------------
    # Helpers
    # ------------------------------------------------------------------

    @staticmethod
    def _parse_profile_summary(raw: str) -> str:
        """Extract a concise summary from profile markdown."""
        if not raw.strip():
            return "（尚无画像）"
        # Return first 500 chars of the markdown
        lines = raw.strip().splitlines()
        summary_lines = []
        for line in lines[:15]:
            if line.startswith("- **"):
                summary_lines.append(line)
        return "\n".join(summary_lines) if summary_lines else raw[:500]

    @staticmethod
    def _user_confirmed_no_change(final_text: str, host: Any) -> bool:
        """Check if the user confirmed no changes needed."""
        answers = host.get_all_answers()
        for answer in answers:
            text = answer.get("text", "")
            if any(kw in text for kw in ["没问题", "不需要", "ok", "OK", "可以", "确认"]):
                return True
        return False

    @staticmethod
    def _is_full_rebuild(final_text: str, host: Any) -> bool:
        """Check if user requested a full rebuild."""
        answers = host.get_all_answers()
        for answer in answers:
            text = answer.get("text", "")
            if any(kw in text for kw in ["重新构建", "重新", "rebuild"]):
                return True
        return False

    @staticmethod
    def _merge_profile(current_raw: str, delta: dict[str, Any]) -> dict[str, Any]:
        """Merge incremental delta into existing profile."""
        from skat.agents.profile.extractor import ProfileExtractor

        # Parse current profile markdown to dict (best effort)
        current = ProfileExtractor._empty_profile()
        if current_raw.strip():
            for line in current_raw.splitlines():
                if line.startswith("- **") and "**: " in line:
                    key_part, _, val_part = line.partition("**: ")
                    key = key_part.replace("- **", "").strip()
                    val = val_part.strip()
                    mapping = {
                        "专业": ("background", "major"),
                        "年级": ("background", "grade"),
                        "知识水平": ("academic_status", "gpa_rank"),
                        "学习风格": ("learning_style", "primary"),
                        "学习目标": ("career_goal", "direction"),
                        "认知风格": ("learning_style", "secondary"),
                    }
                    if key in mapping:
                        section, field = mapping[key]
                        current[section][field] = val
                    elif key == "薄弱知识点":
                        current["weakness"]["current"] = [
                            s.strip() for s in val.split(",") if s.strip()
                        ]
                    elif key == "兴趣偏好":
                        current["skill_stack"]["theory_learning"] = [
                            s.strip() for s in val.split(",") if s.strip()
                        ]

        # Merge delta
        for key, value in delta.items():
            if key in current and isinstance(value, dict) and isinstance(current[key], dict):
                for sub_key, sub_val in value.items():
                    if isinstance(sub_val, list):
                        existing = set(current[key].get(sub_key, []))
                        existing.update(sub_val)
                        current[key][sub_key] = list(existing)
                    elif sub_val:
                        current[key][sub_key] = sub_val
            elif value:
                current[key] = value

        return current


# ------------------------------------------------------------------
# Formatting helpers
# ------------------------------------------------------------------


def _profile_to_markdown(profile: dict[str, Any]) -> str:
    """Convert structured profile dict to Markdown for L3 storage."""
    lines = ["# Student Profile", ""]

    bg = profile.get("background", {})
    if bg.get("grade"):
        lines.append(f"- **年级**: {bg['grade']}")
    if bg.get("major"):
        lines.append(f"- **专业**: {bg['major']}")
    if bg.get("school_tier"):
        lines.append(f"- **学校层级**: {bg['school_tier']}")

    ac = profile.get("academic_status", {})
    if ac.get("gpa_rank"):
        lines.append(f"- **成绩排名**: {ac['gpa_rank']}")
    if ac.get("cet_level"):
        lines.append(f"- **四六级**: {ac['cet_level']}")

    ls = profile.get("learning_style", {})
    if ls.get("primary"):
        lines.append(f"- **学习风格**: {ls['primary']}")
    if ls.get("focus_duration"):
        lines.append(f"- **专注时长**: {ls['focus_duration']}")

    cg = profile.get("career_goal", {})
    if cg.get("direction"):
        lines.append(f"- **学习目标**: {cg['direction']}")
    if cg.get("target_school"):
        lines.append(f"- **目标学校**: {cg['target_school']}")
    if cg.get("target_position"):
        lines.append(f"- **目标岗位**: {cg['target_position']}")

    sk = profile.get("skill_stack", {})
    if sk.get("languages"):
        lines.append(f"- **编程语言**: {', '.join(sk['languages'])}")
    if sk.get("theory_mastered"):
        lines.append(f"- **已掌握理论**: {', '.join(sk['theory_mastered'])}")

    wk = profile.get("weakness", {})
    if wk.get("current"):
        lines.append(f"- **薄弱知识点**: {', '.join(wk['current'])}")
    if wk.get("mastered_recently"):
        lines.append(f"- **最近掌握**: {', '.join(wk['mastered_recently'])}")

    lines.append("")
    return "\n".join(lines)


_QUESTION_MARKER = "###QUESTIONS###"


def _form_facts_text(form: dict[str, Any]) -> str:
    """Bullet list of the fields the student actually filled in."""
    labels = [
        ("grade", "年级"),
        ("major", "专业"),
        ("goal", "未来规划"),
        ("target_school", "目标院校"),
        ("target_job", "目标岗位"),
        ("rank", "成绩排名"),
        ("learning_style", "学习风格"),
        ("focus_duration", "专注时长"),
    ]
    lines: list[str] = []
    for key, label in labels:
        val = form.get(key)
        if val:
            lines.append(f"- {label}：{val}")
    for key, label in (
        ("languages", "编程语言"),
        ("mastered_subjects", "已掌握科目"),
        ("weak_subjects", "薄弱科目"),
    ):
        vals = form.get(key) or []
        if vals:
            lines.append(f"- {label}：{', '.join(vals)}")
    return "\n".join(lines) if lines else "- （学生暂未填写更多信息）"


def _format_profile_table(profile: dict[str, Any]) -> str:
    """Render the 6-dimension profile as a Markdown table."""
    bg = profile.get("background", {})
    ac = profile.get("academic_status", {})
    ls = profile.get("learning_style", {})
    cg = profile.get("career_goal", {})
    sk = profile.get("skill_stack", {})
    wk = profile.get("weakness", {})

    def _join(items: Any) -> str:
        if isinstance(items, list):
            return ", ".join(str(i) for i in items if i) or "—"
        return str(items) if items else "—"

    goal = cg.get("direction", "") or "—"
    if cg.get("target_school"):
        goal = f"{cg['direction']} → {cg['target_school']}"
    elif cg.get("target_position"):
        goal = f"{cg['direction']} → {cg['target_position']}"

    rows = [
        ("🎓 背景", f"{bg.get('grade', '—') or '—'} · {bg.get('major', '—') or '—'}"),
        ("📈 学业", ac.get("gpa_rank", "") or "—"),
        (
            "🧠 学习风格",
            f"{ls.get('primary', '—') or '—'}"
            + (f" · 专注 {ls['focus_duration']}" if ls.get("focus_duration") else ""),
        ),
        ("🎯 目标", goal),
        ("💻 技能栈", _join(sk.get("languages"))),
        ("⚠️ 薄弱点", _join(wk.get("current"))),
    ]
    lines = ["| 画像维度 | 内容 |", "| --- | --- |"]
    lines += [f"| {name} | {val} |" for name, val in rows]
    return "\n".join(lines)


def _fallback_questions(form: dict[str, Any]) -> str:
    """Deterministic 2-3 follow-up questions targeting likely gaps."""
    qs: list[str] = []
    if not (form.get("languages") or []):
        qs.append("你最常用的编程语言是哪一种？目前到什么熟练度？")
    if not (form.get("weak_subjects") or []):
        qs.append("现在哪门课/哪个方向让你最头疼？")
    if form.get("goal") == "考研" and not form.get("target_school"):
        qs.append("考研的话，目标院校或专业大致定了吗？")
    if len(qs) < 2:
        qs.append("你平时更喜欢用整块时间深入，还是碎片时间多次推进？")
    if len(qs) < 2:
        qs.append("接下来 1-2 个月，你最想先攻克什么？")
    items = "\n".join(f"{i + 1}. {q}" for i, q in enumerate(qs[:3]))
    return items


async def _build_form_narrative(
    form: dict[str, Any], profile: dict[str, Any]
) -> str:
    """Assemble intro + profile table + follow-up questions.

    The table is built deterministically (always correct); the intro and
    questions come from the LLM with a deterministic fallback so the turn
    always completes even if the model is unavailable.
    """
    table = _format_profile_table(profile)
    facts = _form_facts_text(form)
    intro = ""
    questions = ""

    system_prompt = "你是 Skat 的 AI 学习导师，热情、简洁、有洞察力，像朋友一样和学生聊天。"
    user_prompt = (
        "学生刚填写了学习画像表单，已知信息：\n"
        f"{facts}\n\n"
        "请用中文输出两部分，中间用一行单独的标记 "
        f"{_QUESTION_MARKER} 分隔：\n"
        "第一部分：2-4 句话的「初步了解」，点出他的特点、阶段和潜在方向，语气亲切；"
        "不要用标题，不要列表。\n"
        f"{_QUESTION_MARKER}\n"
        "第二部分：针对表单里缺失或模糊的地方，提出 2-3 个简短问题，用有序列表（1. 2. 3.），"
        "每个问题尽量给出方向或示例，方便学生快速回答。\n"
        "不要输出表格，不要客套开场白。"
    )
    try:
        from skat.services.llm import complete as llm_complete

        raw = await llm_complete(
            prompt=user_prompt,
            system_prompt=system_prompt,
            temperature=0.5,
            max_tokens=700,
        )
        if raw and _QUESTION_MARKER in raw:
            head, _, tail = raw.partition(_QUESTION_MARKER)
            intro = head.strip()
            questions = tail.strip()
        elif raw and raw.strip():
            intro = raw.strip()
    except Exception as exc:  # pragma: no cover — LLM is best-effort here
        logger.warning("profile narrative LLM failed: %s", exc)

    if not intro:
        bg = profile.get("background", {})
        intro = (
            f"我大概认识你啦——一名{bg.get('grade', '') or ''}的"
            f"{bg.get('major', '') or '同学'}，目标是"
            f"{profile.get('career_goal', {}).get('direction', '稳步提升') or '稳步提升'}。"
            "下面是我整理的初步画像，我们可以再一起完善它。"
        )
    if not questions:
        questions = _fallback_questions(form)

    return (
        "## 👋 Skat 对你的初步了解\n\n"
        f"{intro}\n\n"
        f"{table}\n\n"
        "## 还想多了解你一点\n\n"
        f"{questions}\n\n"
        "_直接在对话里回答即可，我会把这些补充到你的画像中。_"
    )


def _form_config_to_profile(form: dict[str, Any]) -> dict[str, Any]:
    """Convert form config from right-side panel to 6-dimension profile."""
    return {
        "background": {
            "grade": form.get("grade", ""),
            "major": form.get("major", ""),
            "school_tier": "",
        },
        "academic_status": {
            "gpa_rank": form.get("rank", ""),
            "cet_level": "",
            "current_focus": "",
        },
        "learning_style": {
            "primary": form.get("learning_style", ""),
            "secondary": "",
            "focus_duration": form.get("focus_duration", ""),
        },
        "career_goal": {
            "direction": form.get("goal", ""),
            "target_school": form.get("target_school", ""),
            "target_position": form.get("target_job", ""),
        },
        "skill_stack": {
            "languages": form.get("languages", []),
            "frameworks": [],
            "theory_mastered": form.get("mastered_subjects", []),
            "theory_learning": [],
        },
        "weakness": {
            "current": form.get("weak_subjects", []),
            "mastered_recently": [],
            "source": "form",
        },
    }


def _format_profile_summary(profile: dict[str, Any]) -> str:
    """Format a user-facing profile summary."""
    lines = ["## ✅ 学生画像已生成", ""]

    bg = profile.get("background", {})
    lines.append(f"🎓 **基础背景**：{bg.get('grade', '')} · {bg.get('major', '')}")

    ac = profile.get("academic_status", {})
    if ac.get("gpa_rank"):
        lines.append(f"📈 **学业状态**：排名 {ac['gpa_rank']}")

    ls = profile.get("learning_style", {})
    if ls.get("primary"):
        style = ls["primary"]
        if ls.get("secondary"):
            style += f" + {ls['secondary']}"
        lines.append(f"🧠 **学习风格**：{style}")

    cg = profile.get("career_goal", {})
    goal = cg.get("direction", "")
    if cg.get("target_school"):
        goal += f" → {cg['target_school']}"
    if goal:
        lines.append(f"🎯 **发展目标**：{goal}")

    sk = profile.get("skill_stack", {})
    if sk.get("languages"):
        lines.append(f"💻 **技能栈**：{', '.join(sk['languages'])}")

    wk = profile.get("weakness", {})
    if wk.get("current"):
        lines.append(f"⚠️ **薄弱点**：{', '.join(wk['current'])}")

    lines.append("")
    lines.append("画像会根据你后续的学习和测评自动更新。")
    return "\n".join(lines)
