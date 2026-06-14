"""Learning Path capability — generates personalized learning paths.

Reads the student profile from L3 Memory, combines with the user's goal,
and generates a structured learning path stored in SQLite.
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


class LearningPathCapability(BaseCapability):
    manifest = CapabilityManifest(
        name="learning_path",
        description="根据学生画像规划个性化学习路径。",
        stages=["analyzing", "planning", "generating"],
        tools_used=["rag", "read_memory"],
        cli_aliases=["path"],
        request_schema=get_capability_request_schema("learning_path"),
    )

    async def run(self, context: UnifiedContext, stream: StreamBus) -> None:
        from skat.agents.path.planner import PathPlanner
        from skat.core.agentic.usage import UsageTracker
        from skat.services.learning_path import get_learning_path_store
        from skat.services.memory import get_memory_store

        usage = UsageTracker()

        # 1. Read student profile
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="learning_path",
            stage="analyzing",
            content=json.dumps({
                "agent": "PathAgent",
                "status": "running",
                "message": "依据你的学生画像，Skat 正在为你规划学习路径...",
            }),
        ))

        memory_store = get_memory_store()
        profile_text = memory_store.read_raw("L3", "profile")

        # 2. Plan the path
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="learning_path",
            stage="planning",
            content=json.dumps({
                "agent": "PathAgent",
                "status": "running",
                "message": "正在规划学习路径...",
            }),
        ))

        planner = PathPlanner(language=context.language)
        nodes = await planner.plan(
            goal=context.user_message,
            profile_text=profile_text,
            knowledge_bases=context.knowledge_bases,
            usage=usage,
        )

        if not nodes:
            await stream.error("路径规划失败，请重试或提供更多学习目标信息。", source="learning_path")
            return

        # 2.5 Attach learning resources (GitHub projects + video search links)
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="learning_path",
            stage="planning",
            content=json.dumps({
                "agent": "PathAgent",
                "status": "running",
                "message": "正在为各节点检索 GitHub 项目与视频资源...",
            }),
        ))
        await _attach_resources(nodes)

        # 3. Persist to SQLite
        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="learning_path",
            stage="generating",
            content=json.dumps({
                "agent": "PathAgent",
                "status": "running",
                "message": f"已规划 {len(nodes)} 个学习节点，正在保存...",
            }),
        ))

        path_store = get_learning_path_store()
        title = f"学习路径：{context.user_message[:30]}"
        path = await path_store.create_path(
            title=title,
            goal=context.user_message,
            profile_snapshot=profile_text,
            nodes=nodes,
        )

        await stream.emit(StreamEvent(
            type=StreamEventType.AGENT_STATUS,
            source="learning_path",
            stage="generating",
            content=json.dumps({
                "agent": "PathAgent",
                "status": "completed",
                "message": f"学习路径已生成，共 {len(nodes)} 个节点",
                "path_id": path.id,
            }),
        ))

        # 4. Format response
        response_text = _format_path_response(path.title, nodes)
        await emit_capability_result(
            stream,
            {
                "response": response_text,
                "path_id": path.id,
                "path": path.to_dict(),
            },
            source="learning_path",
            usage=usage,
        )


async def _attach_resources(nodes: list[dict[str, Any]]) -> None:
    """Attach docs/videos/mind-maps (instant) + GitHub repos (best-effort).

    Non-network resources are filled immediately. GitHub repo search uses a
    small concurrency cap to avoid secondary rate limits on the search API.
    """
    import asyncio

    from skat.services.github_resources import base_resources, search_github_repos

    for node in nodes:
        label = (node.get("title") or "").strip()
        node["resources"] = base_resources(label)

    sem = asyncio.Semaphore(2)

    async def _one(node: dict[str, Any]) -> None:
        keyword = _github_search_keyword(node)
        if not keyword:
            return
        async with sem:
            node["resources"]["repos"] = await search_github_repos(keyword, max_repos=3)

    try:
        await asyncio.wait_for(
            asyncio.gather(*(_one(n) for n in nodes)),
            timeout=45.0,
        )
    except asyncio.TimeoutError:
        filled = sum(1 for n in nodes if (n.get("resources") or {}).get("repos"))
        logger.warning(
            "GitHub repo enrichment timed out after 45s (%d/%d nodes have repos)",
            filled,
            len(nodes),
        )
    except Exception as exc:  # pragma: no cover — defensive
        logger.warning("resource enrichment failed: %s", exc)


def _github_search_keyword(node: dict[str, Any]) -> str:
    """English GitHub search phrase from planner; avoid raw Chinese titles."""
    for key in ("github_query", "github_keywords", "search_query"):
        val = (node.get(key) or "").strip()
        if val:
            return val
    title = (node.get("title") or "").strip()
    if title and _looks_english_technical(title):
        return title
    logger.warning(
        "Node %r missing github_query; skipping GitHub search (title too vague)",
        title,
    )
    return ""


    return ""


def _looks_english_technical(text: str) -> bool:
    """True when text is mostly ASCII (legacy paths without github_query)."""
    if not text:
        return False
    ascii_chars = sum(1 for ch in text if ord(ch) < 128)
    return ascii_chars / len(text) >= 0.7


def _format_path_response(title: str, nodes: list[dict[str, Any]]) -> str:
    lines = [f"## 🗺️ {title}", ""]
    for i, node in enumerate(nodes, 1):
        days = node.get("estimated_days", "?")
        lines.append(f"### 节点 {i}：{node.get('title', '')}")
        lines.append(node.get("description", ""))
        lines.append(f"⏱️ 预估 {days} 天")
        if node.get("knowledge_base"):
            lines.append(f"📚 关联知识库：{node['knowledge_base']}")
        resources = node.get("resources") or {}
        repos = resources.get("repos") or []
        videos = resources.get("videos") or []
        docs = resources.get("docs") or []
        mindmaps = resources.get("mindmaps") or []
        if repos:
            lines.append("💻 代码 / GitHub 项目：")
            for r in repos:
                stars = r.get("stars", 0)
                desc = r.get("description", "")
                desc_part = f" — {desc}" if desc else ""
                lines.append(f"- [{r.get('name', '')}]({r.get('url', '')}) ⭐{stars}{desc_part}")
        if docs:
            lines.append("📄 文档资料：")
            for d in docs:
                lines.append(f"- [{d.get('title', '')}]({d.get('url', '')})")
        if mindmaps:
            lines.append("🧠 思维导图：")
            for m in mindmaps:
                lines.append(f"- [{m.get('title', '')}]({m.get('url', '')})")
        if videos:
            lines.append("🎬 视频教程：")
            for v in videos:
                lines.append(f"- [{v.get('title', '')}]({v.get('url', '')})")
        lines.append("")
    total = sum(n.get("estimated_days", 0) for n in nodes)
    lines.append(f"**总计预估：{total} 天**")
    return "\n".join(lines)
