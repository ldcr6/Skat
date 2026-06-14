"""ProfileLoopHost — manages ask_user interaction for profile building.

Implements the LoopHost protocol for the ProfileCapability's cold-start
and update flows. Follows the same pattern as Research Pipeline's
_RephraseLoopHost.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from skat.core.agentic import DispatchOutcome
from skat.core.context import UnifiedContext
from skat.core.stream import StreamEvent, StreamEventType
from skat.core.stream_bus import StreamBus
from skat.core.trace import build_trace_metadata, new_call_id

logger = logging.getLogger(__name__)


class ProfileLoopHost:
    """LoopHost that restricts tool calls to ask_user only.

    Tracks Q&A rounds and records all answers for later extraction.
    """

    def __init__(
        self,
        *,
        stream: StreamBus,
        context: UnifiedContext,
        client: Any,
        max_rounds: int = 3,
    ):
        self._stream = stream
        self._context = context
        self._client = client
        self._max_rounds = max_rounds
        self._ask_user_rounds = 0
        self._qa_records: list[dict[str, Any]] = []
        self._trace_meta: dict[str, Any] = {}
        self._final_meta: dict[str, Any] = {}

    # -- LoopHost protocol methods --

    async def guard_context_window(self, messages: list[dict[str, Any]]) -> None:
        """No-op for profile — conversations are short."""
        pass

    def build_iteration_trace_meta(
        self, iteration: int
    ) -> tuple[dict[str, Any], dict[str, Any]]:
        call_id = new_call_id()
        self._trace_meta = build_trace_metadata(
            call_id=call_id,
            agent_name="profile",
            stage="asking",
        )
        self._final_meta = {**self._trace_meta, "call_kind": "llm_final_response"}
        return self._trace_meta, self._final_meta

    async def dispatch_tools(
        self,
        *,
        iteration: int,
        tool_calls: list[dict[str, Any]],
    ) -> DispatchOutcome:
        """Execute ask_user tool calls; reject all others."""
        from skat.runtime.registry.tool_registry import get_tool_registry

        registry = get_tool_registry()
        outcome = DispatchOutcome()

        for tc in tool_calls:
            fn = tc.get("function", {})
            name = fn.get("name", "")

            if name != "ask_user":
                # Reject non-ask_user tools
                outcome.tool_messages.append({
                    "role": "tool",
                    "tool_call_id": tc.get("id", ""),
                    "content": json.dumps({
                        "error": f"Profile mode only allows ask_user. Got: {name}"
                    }),
                })
                continue

            # Check round limit
            if self._ask_user_rounds >= self._max_rounds:
                outcome.tool_messages.append({
                    "role": "tool",
                    "tool_call_id": tc.get("id", ""),
                    "content": json.dumps({
                        "error": "已达到最大问答轮数，请直接 FINISH 总结。"
                    }),
                })
                continue

            # Execute ask_user
            self._ask_user_rounds += 1
            tool = registry.get("ask_user")
            if not tool:
                continue

            try:
                args = json.loads(fn.get("arguments", "{}"))
                result = await tool.execute(**args)

                # Check if tool requests pause (ask_user does)
                if hasattr(result, "pause_for_user") and result.pause_for_user:
                    outcome.pause = True
                    outcome.pause_payload = result.metadata
                    outcome.pause_tool_call_id = tc.get("id", "")

                    # Record the questions for later
                    ask_payload = result.metadata.get("ask_user", {})
                    self._qa_records.append({
                        "round": self._ask_user_rounds,
                        "questions": ask_payload.get("questions", []),
                        "answers": None,  # Will be filled after user replies
                    })

                    outcome.tool_messages.append({
                        "role": "tool",
                        "tool_call_id": tc.get("id", ""),
                        "content": result.content or "等待学生回答...",
                        **({"metadata": result.metadata} if result.metadata else {}),
                    })
                else:
                    outcome.tool_messages.append({
                        "role": "tool",
                        "tool_call_id": tc.get("id", ""),
                        "content": result.content or "",
                    })

            except Exception as e:
                logger.warning("ask_user execution failed: %s", e)
                outcome.tool_messages.append({
                    "role": "tool",
                    "tool_call_id": tc.get("id", ""),
                    "content": json.dumps({"error": str(e)}),
                })

        return outcome

    async def resolve_pause(self, dispatch: DispatchOutcome) -> bool:
        """Wait for user reply and record answers.

        The turn runtime passes ``wait_for_user_reply`` via context.metadata.
        """
        if not dispatch.pause_payload:
            return True

        # Get the wait function from context metadata
        wait_fn = self._context.metadata.get("wait_for_user_reply")
        if not wait_fn:
            logger.warning("No wait_for_user_reply in context metadata")
            return True

        try:
            reply = await wait_fn()
        except Exception as e:
            logger.warning("Failed to wait for user reply: %s", e)
            return True

        if reply:
            # Record answers
            answers = self._normalize_reply(reply)
            if self._qa_records and self._qa_records[-1]["answers"] is None:
                self._qa_records[-1]["answers"] = answers

            # Inject reply as tool message
            for msg in dispatch.tool_messages:
                if msg.get("tool_call_id") == dispatch.pause_tool_call_id:
                    msg["content"] = json.dumps(
                        {"user_reply": reply}, ensure_ascii=False
                    )
                    break

        return True

    async def emit_terminator(self, payload: dict[str, Any] | None) -> None:
        """Emit terminating tool content."""
        if payload:
            await self._stream.emit(StreamEvent(
                type=StreamEventType.CONTENT,
                source="profile",
                stage="asking",
                content=payload.get("content", ""),
                metadata=self._final_meta,
            ))

    async def emit_final(self, text: str, final_meta: dict[str, Any]) -> None:
        """Emit FINISH text."""
        await self._stream.emit(StreamEvent(
            type=StreamEventType.CONTENT,
            source="profile",
            stage="asking",
            content=text,
            metadata=final_meta,
        ))

    async def validate_terminal(self, label: str, text: str) -> str | None:
        """Accept FINISH unconditionally."""
        return None

    def assistant_message_with_tool_calls(
        self,
        *,
        content: str,
        tool_calls: list[dict[str, Any]],
    ) -> dict[str, Any]:
        msg: dict[str, Any] = {"role": "assistant", "content": content}
        if tool_calls:
            msg["tool_calls"] = tool_calls
        return msg

    # -- Public helpers --

    def format_qa_records(self) -> str:
        """Format all Q&A records into a readable string for extraction."""
        if not self._qa_records:
            return ""

        lines = []
        for record in self._qa_records:
            round_num = record["round"]
            lines.append(f"### 第 {round_num} 轮问答")

            questions = record.get("questions", [])
            answers = record.get("answers", [])

            for i, q in enumerate(questions):
                prompt = q.get("prompt", "")
                options = q.get("options", [])
                lines.append(f"**问**：{prompt}")
                if options:
                    lines.append(f"选项：{', '.join(options)}")

                # Find matching answer
                answer_text = ""
                if answers and i < len(answers):
                    answer_text = answers[i].get("text", "")
                if answer_text:
                    lines.append(f"**答**：{answer_text}")
                else:
                    lines.append("**答**：（未回答）")
                lines.append("")

        return "\n".join(lines)

    def get_all_answers(self) -> list[dict[str, str]]:
        """Get all answers across all rounds."""
        all_answers = []
        for record in self._qa_records:
            answers = record.get("answers", [])
            if answers:
                all_answers.extend(answers)
        return all_answers

    # -- Private helpers --

    @staticmethod
    def _normalize_reply(raw: Any) -> list[dict[str, str]]:
        """Normalize user reply to answer list."""
        if isinstance(raw, str):
            return [{"questionId": "default", "text": raw}]
        if isinstance(raw, dict):
            text = str(raw.get("text") or "")
            answers_raw = raw.get("answers")
            if answers_raw and isinstance(answers_raw, list):
                return [
                    {
                        "questionId": str(a.get("questionId", "")),
                        "text": str(a.get("text", "")),
                    }
                    for a in answers_raw
                ]
            if text:
                return [{"questionId": "default", "text": text}]
        return []
