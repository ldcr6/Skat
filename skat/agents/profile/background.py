"""Background profile extraction — implicit mode.

Runs asynchronously after every N turns of chat/solve/question.
Extracts weakness and skill_stack changes from recent conversation
and silently updates L3 Memory.

Triggered by turn_runtime after turn completion.
"""

from __future__ import annotations

import asyncio
import json
import logging
from typing import Any

logger = logging.getLogger(__name__)

# How many turns between background extractions
PROFILE_UPDATE_INTERVAL = 5

# In-memory counter per session (resets on server restart)
_turn_counters: dict[str, int] = {}


def should_run_background_extraction(session_id: str) -> bool:
    """Check if enough turns have passed since last extraction."""
    count = _turn_counters.get(session_id, 0) + 1
    _turn_counters[session_id] = count
    return count % PROFILE_UPDATE_INTERVAL == 0


def trigger_background_extraction(
    session_id: str,
    recent_messages: list[dict[str, Any]],
) -> None:
    """Fire-and-forget background extraction."""
    asyncio.create_task(
        _run_background_extraction(session_id, recent_messages)
    )


async def _run_background_extraction(
    session_id: str,
    recent_messages: list[dict[str, Any]],
) -> None:
    """Background task: extract profile changes from recent conversations."""
    try:
        from skat.agents.profile.extractor import ProfileExtractor
        from skat.services.memory import get_memory_store

        store = get_memory_store()
        current_profile = store.read_raw("L3", "profile")

        # Skip if no profile yet (cold start not done)
        if not current_profile.strip():
            return

        # Format recent conversations
        conversations = _format_conversations(recent_messages)
        if not conversations:
            return

        # Run incremental extraction
        extractor = ProfileExtractor(language="zh")
        delta = await extractor.extract_incremental(
            current_profile=current_profile,
            recent_conversations=conversations,
        )

        # Skip if nothing changed
        if not delta:
            return

        # Merge and persist
        merged = _merge_incremental(current_profile, delta)
        if merged:
            await store.overwrite_doc("L3", "profile", merged)
            logger.info(
                "Background profile update for session %s: %s",
                session_id,
                json.dumps(delta, ensure_ascii=False)[:200],
            )

    except Exception as e:
        logger.debug("Background profile extraction failed: %s", e)


def _format_conversations(messages: list[dict[str, Any]]) -> str:
    """Format recent messages into readable conversation text."""
    if not messages:
        return ""

    lines = []
    for msg in messages[-10:]:  # Last 10 messages
        role = msg.get("role", "user")
        content = msg.get("content", "")
        if not content:
            continue
        # Truncate long messages
        if len(content) > 500:
            content = content[:500] + "..."
        label = "学生" if role == "user" else "AI"
        lines.append(f"[{role}] {label}: {content}")

    return "\n".join(lines)


def _merge_incremental(current_raw: str, delta: dict[str, Any]) -> str | None:
    """Merge incremental delta into existing profile markdown."""
    if not delta or not current_raw.strip():
        return None

    # Parse current profile
    lines = current_raw.strip().splitlines()
    new_lines = []
    weakness_line_idx = None
    mastered_line_idx = None

    for i, line in enumerate(lines):
        if line.startswith("- **薄弱知识点**"):
            weakness_line_idx = i
        elif line.startswith("- **最近掌握**"):
            mastered_line_idx = i
        new_lines.append(line)

    # Update weakness
    weakness_delta = delta.get("weakness", {})
    if weakness_delta:
        current_weakness = weakness_delta.get("current", [])
        mastered = weakness_delta.get("mastered_recently", [])

        if current_weakness:
            # Replace or add weakness line
            weakness_text = ", ".join(current_weakness)
            new_weakness_line = f"- **薄弱知识点**: {weakness_text}"
            if weakness_line_idx is not None:
                new_lines[weakness_line_idx] = new_weakness_line
            else:
                new_lines.append(new_weakness_line)

        if mastered:
            mastered_text = ", ".join(mastered)
            new_mastered_line = f"- **最近掌握**: {mastered_text}"
            if mastered_line_idx is not None:
                new_lines[mastered_line_idx] = new_mastered_line
            else:
                new_lines.append(new_mastered_line)

    return "\n".join(new_lines)
