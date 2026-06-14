"""Assessment capability — diagnostic, formative, and summative evaluation.

Three-phase pipeline:
1. Generate questions based on student profile + topic
2. Present questions to user (via ask_user or pre-supplied answers)
3. Evaluate answers, update profile weak_points, generate report
"""

from __future__ import annotations

import json
import logging
from typing import Any

from skat.capabilities._shared import emit_capability_result
from skat.capabilities.request_contracts import get_capability_request_schema
from skat.core.capability_protocol import BaseCapability, CapabilityManifest
from skat.core.context import UnifiedContext
from skat.core.stream import StreamEvent, StreamEventType
from skat.core.stream_bus import StreamBus

logger = logging.getLogger(__name__)


class AssessmentCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="assessment",
        description="综合学习效果评估：出题 → 答题 → 评分 → 画像更新。",
        stages=["diagnosing", "testing", "evaluating", "reporting"],
        tools_used=["rag", "read_memory"],
        cli_aliases=["assess", "test"],
        request_schema=get_capability_request_schema("assessment"),
    )

    async def run(self, context: UnifiedContext, stream: StreamBus) -> None:
        from skat.agents.assessment.evaluator import QuestionGenerator
        from skat.core.agentic.usage import UsageTracker
        from skat.services.assessment import get_assessment_store
        from skat.services.memory import get_memory_store

        usage = UsageTracker()
        store = get_assessment_store()
        memory_store = get_memory_store()
        profile_text = memory_store.read_raw("L3", "profile")
        user_msg = (context.user_message or "").strip()

        # --- Answer turn? If a recent assessment is still in progress and the
        # current message isn't a "start" request, treat it as the answers. ---
        pending = await _find_pending(store)
        if pending and not _looks_like_start(user_msg):
            questions: list[dict[str, Any]] = []
            q_ids: list[str] = []
            for q in pending.questions:
                try:
                    questions.append(json.loads(q.quiz_content))
                    q_ids.append(q.id)
                except (json.JSONDecodeError, TypeError):
                    continue
            if questions:
                answers = _parse_answers(user_msg, len(questions))
                await self._evaluate_answers(
                    stream, store, pending.id, questions, q_ids, answers, usage
                )
                return

        # 1. Read student profile
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="assessment",
            stage="diagnosing",
            content=json.dumps({
                "agent": "EvalAgent",
                "status": "running",
                "message": "依据你的学生画像，Skat 正在为你智能出题...",
            }),
        ))

        # Determine topic and question count from user message
        topic = user_msg or "综合能力测评"
        num_questions = 5  # Default

        # 2. Generate questions
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="assessment",
            stage="testing",
            content=json.dumps({
                "agent": "EvalAgent",
                "status": "running",
                "message": f"正在生成测评题目（主题：{topic[:20]}）...",
            }),
        ))

        qg = QuestionGenerator(language=context.language)
        questions = await qg.generate(
            topic=topic,
            num_questions=num_questions,
            profile_text=profile_text,
            usage=usage,
        )

        if not questions:
            await stream.error("题目生成失败，请重试。", source="assessment")
            return

        # 3. Persist assessment (keep the per-question ids for grading later)
        assessment = await store.create_assessment(assessment_type="formative")
        for i, q in enumerate(questions):
            await store.add_question(
                assessment_id=assessment.id,
                quiz_content=json.dumps(q, ensure_ascii=False),
                seq_order=i,
            )

        # 4. Check if answers are pre-supplied in metadata (CLI / SDK path)
        pre_answers = context.metadata.get("assessment_answers")

        if pre_answers and isinstance(pre_answers, list):
            full = await store.get_assessment(assessment.id)
            q_ids = [q.id for q in full.questions] if full else []
            await self._evaluate_answers(
                stream, store, assessment.id, questions, q_ids, pre_answers, usage
            )
        else:
            # Present questions and wait for the user to answer in a new turn.
            questions_text = _format_questions_for_user(questions)
            await stream.emit(StreamEvent(
                type=StreamEventType.AGENT_STATUS,
                source="assessment",
                stage="testing",
                content=json.dumps({
                    "agent": "EvalAgent",
                    "status": "completed",
                    "message": f"已生成 {len(questions)} 道题目，等待作答",
                    "assessment_id": assessment.id,
                }),
            ))

            await emit_capability_result(
                stream,
                {
                    "response": (
                        f"## 📝 综合测评\n\n{questions_text}\n\n"
                        f"请直接输入你的答案（可按 `1. xxx 2. xxx` 编号作答），"
                        f"我会为你评分并分析薄弱点。"
                    ),
                    "assessment_id": assessment.id,
                    "questions": questions,
                },
                source="assessment",
                usage=usage,
            )

    async def _evaluate_answers(
        self,
        stream: StreamBus,
        store: Any,
        assessment_id: str,
        questions: list[dict[str, Any]],
        question_ids: list[str],
        answers: list[str],
        usage: Any,
    ) -> None:
        """Evaluate answers and generate report."""
        from skat.agents.assessment.evaluator import AnswerEvaluator
        from skat.services.memory import get_memory_store

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="assessment",
            stage="evaluating",
            content=json.dumps({
                "agent": "EvalAgent",
                "status": "running",
                "message": "正在评估答案...",
            }),
        ))

        evaluator = AnswerEvaluator()
        result = await evaluator.evaluate(
            questions=questions, answers=answers, usage=usage
        )

        # Persist individual answers against their real question ids.
        for r in result.get("results", []):
            idx = r.get("question_index", 0)
            if 0 <= idx < len(question_ids):
                await store.submit_answer(
                    question_id=question_ids[idx],
                    user_answer=answers[idx] if idx < len(answers) else "",
                    is_correct=r.get("is_correct", False),
                    score=r.get("score", 0),
                    ai_feedback=r.get("feedback", ""),
                )

        # Complete assessment
        await store.complete_assessment(
            assessment_id=assessment_id,
            total_score=result.get("total_score", 0),
            ability_json=result.get("ability", {}),
            weak_points=result.get("weak_points", []),
            ai_analysis=result.get("analysis", ""),
        )

        # Update L3 profile weak_points
        weak_points = result.get("weak_points", [])
        if weak_points:
            memory_store = get_memory_store()
            current = memory_store.read_raw("L3", "profile")
            if current:
                # Append weak points info
                updated = current.rstrip() + f"\n\n## 测评发现的薄弱点\n"
                for wp in weak_points:
                    updated += f"- {wp}\n"
                await memory_store.overwrite_doc("L3", "profile", updated)

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="assessment",
            stage="reporting",
            content=json.dumps({
                "agent": "EvalAgent",
                "status": "completed",
                "message": f"测评完成，总分：{result.get('total_score', 0)}",
                "assessment_id": assessment_id,
            }),
        ))

        # Format report
        report = _format_report(result)
        await emit_capability_result(
            stream,
            {
                "response": report,
                "assessment_id": assessment_id,
                "evaluation": result,
            },
            source="assessment",
            usage=usage,
        )


async def _find_pending(store: Any) -> Any:
    """Return the most recent in-progress assessment that has questions."""
    try:
        items = await store.list_assessments()
    except Exception:  # pragma: no cover — storage guard
        return None
    for a in items:  # list_assessments returns newest first
        if a.status == "in_progress":
            full = await store.get_assessment(a.id)
            if full and full.questions:
                return full
    return None


# Phrases that signal the user wants to *start* a new assessment rather than
# submit answers to a pending one.
_START_MARKERS = (
    "对我进行综合测评",
    "依据我的学生画像出题",
    "开始测评",
    "综合测评",
    "给我出题",
    "出几道题",
    "测一下",
)


def _looks_like_start(message: str) -> bool:
    return any(m in message for m in _START_MARKERS)


def _parse_answers(text: str, n: int) -> list[str]:
    """Split a free-form answer block into ``n`` per-question answers.

    Handles numbered answers (``1. A``, ``1、A``, ``(1) A``, ``第1题：A``) and
    falls back to newline splitting, then to a single block. Always returns a
    list of length ``n`` (padded with empty strings).
    """
    import re

    text = (text or "").strip()
    if n <= 0:
        return []

    marker = r"(?:第?\s*\d+\s*[\.、)）:：题]+|\(\d+\)|（\d+）)"
    chunks = [p.strip() for p in re.split(marker, text) if p.strip()]
    if len(chunks) < n:
        chunks = [ln.strip() for ln in text.splitlines() if ln.strip()]
    if len(chunks) < n:
        chunks = chunks or ([text] if text else [])

    chunks = chunks[:n]
    chunks += [""] * (n - len(chunks))
    return chunks


def _format_questions_for_user(questions: list[dict[str, Any]]) -> str:
    lines = []
    for i, q in enumerate(questions, 1):
        qtype = q.get("type", "未知")
        lines.append(f"**第{i}题（{qtype}）**")
        lines.append(q.get("question", ""))
        options = q.get("options", [])
        if options:
            for opt in options:
                lines.append(f"  {opt}")
        lines.append("")
    return "\n".join(lines)


def _format_report(result: dict[str, Any]) -> str:
    lines = [
        "## 📊 测评报告",
        "",
        f"**总分：{result.get('total_score', 0)} 分**",
        "",
    ]

    ability = result.get("ability", {})
    if ability:
        lines.append("### 各维度能力")
        for topic, score in ability.items():
            bar = "█" * int(score / 10) + "░" * (10 - int(score / 10))
            lines.append(f"- {topic}：{bar} {score}")
        lines.append("")

    weak = result.get("weak_points", [])
    if weak:
        lines.append("### ⚠️ 薄弱知识点")
        for wp in weak:
            lines.append(f"- {wp}")
        lines.append("")

    analysis = result.get("analysis", "")
    if analysis:
        lines.append("### 💡 综合分析")
        lines.append(analysis)

    # Individual question feedback
    results = result.get("results", [])
    if results:
        lines.append("\n### 逐题反馈")
        for r in results:
            icon = "✅" if r.get("is_correct") else "❌"
            lines.append(
                f"{icon} 第{r.get('question_index', 0) + 1}题 "
                f"({r.get('score', 0)}分)：{r.get('feedback', '')}"
            )

    return "\n".join(lines)
