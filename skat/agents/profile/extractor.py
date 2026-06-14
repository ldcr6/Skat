"""ProfileExtractor — LLM-based structured profile extraction.

Supports two modes:
1. Cold start: extract full profile from ask_user Q&A records
2. Incremental: extract changes from daily chat conversations
"""

from __future__ import annotations

import json
import logging
from typing import Any

from skat.agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)

# 6-dimension profile schema
PROFILE_SCHEMA = {
    "type": "object",
    "properties": {
        "background": {
            "type": "object",
            "properties": {
                "grade": {"type": "string", "description": "年级"},
                "major": {"type": "string", "description": "专业方向"},
                "school_tier": {"type": "string", "description": "学校层级"},
            },
            "required": ["grade", "major"],
        },
        "academic_status": {
            "type": "object",
            "properties": {
                "gpa_rank": {"type": "string", "description": "成绩排名"},
                "cet_level": {"type": "string", "description": "四六级"},
                "current_focus": {"type": "string", "description": "当前重点"},
            },
        },
        "learning_style": {
            "type": "object",
            "properties": {
                "primary": {"type": "string", "description": "主要学习风格"},
                "secondary": {"type": "string", "description": "次要学习风格"},
                "focus_duration": {"type": "string", "description": "专注时长"},
                "preference": {"type": "string", "description": "学习偏好"},
            },
        },
        "career_goal": {
            "type": "object",
            "properties": {
                "direction": {"type": "string", "description": "方向：考研/就业/出国"},
                "target_school": {"type": "string", "description": "目标学校"},
                "target_position": {"type": "string", "description": "目标岗位"},
            },
        },
        "skill_stack": {
            "type": "object",
            "properties": {
                "languages": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "编程语言",
                },
                "frameworks": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "框架",
                },
                "theory_mastered": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "已掌握理论",
                },
                "theory_learning": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "学习中的理论",
                },
            },
        },
        "weakness": {
            "type": "object",
            "properties": {
                "current": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "当前薄弱点",
                },
                "mastered_recently": {
                    "type": "array",
                    "items": {"type": "string"},
                    "description": "最近掌握",
                },
                "source": {"type": "string", "description": "来源"},
            },
        },
    },
    "required": [
        "background",
        "academic_status",
        "learning_style",
        "career_goal",
        "skill_stack",
        "weakness",
    ],
}


class ProfileExtractor(BaseAgent):
    """LLM-based student profile extractor with two modes."""

    def __init__(self, language: str = "zh", **kwargs):
        super().__init__(
            module_name="profile",
            agent_name="profile_extractor",
            language=language,
            **kwargs,
        )

    def _get_response_format(self) -> dict[str, Any]:
        return {
            "type": "json_schema",
            "json_schema": {"name": "student_profile", "schema": PROFILE_SCHEMA},
        }

    def _get_incremental_schema(self) -> dict[str, Any]:
        """Subset schema for incremental updates — only weakness + skill_stack."""
        return {
            "type": "json_schema",
            "json_schema": {
                "name": "profile_increment",
                "schema": {
                    "type": "object",
                    "properties": {
                        "skill_stack": PROFILE_SCHEMA["properties"]["skill_stack"],
                        "weakness": PROFILE_SCHEMA["properties"]["weakness"],
                    },
                },
            },
        }

    async def extract_from_qa(
        self,
        qa_records: str,
        usage: Any = None,
    ) -> dict[str, Any]:
        """Cold start: extract full profile from ask_user Q&A records."""

        system_prompt = self.get_prompt("cold_start", "system", "")
        if not system_prompt:
            system_prompt = self._fallback_cold_start_system()

        user_prompt = self.get_prompt("cold_start", "user_template", "")
        if not user_prompt:
            user_prompt = "## 学生问答记录\n{qa_records}\n\n请输出完整的 6 维度画像 JSON。"
        user_prompt = user_prompt.replace("{qa_records}", qa_records)

        try:
            response = await self.call_llm(
                user_prompt=user_prompt,
                system_prompt=system_prompt,
                response_format=self._get_response_format(),
                stage="cold_start_extract",
            )
            result = json.loads(response)
            if usage:
                usage.add_usage(
                    agent_name="profile_extractor_cold_start",
                    model=self.get_model(),
                    system_prompt=system_prompt,
                    user_prompt=user_prompt,
                    response_text=response,
                )
            return self._normalize_profile(result)
        except (json.JSONDecodeError, Exception) as e:
            logger.warning("Cold start extraction failed: %s", e)
            return self._empty_profile()

    async def extract_incremental(
        self,
        current_profile: str,
        recent_conversations: str,
        usage: Any = None,
    ) -> dict[str, Any]:
        """Incremental: extract changes from daily chat conversations."""

        system_prompt = self.get_prompt("incremental", "system", "")
        if not system_prompt:
            system_prompt = self._fallback_incremental_system()

        user_prompt = self.get_prompt("incremental", "user_template", "")
        if not user_prompt:
            user_prompt = (
                "## 当前画像\n{current_profile}\n\n"
                "## 最近对话\n{recent_conversations}\n\n"
                "请输出增量更新 JSON（只包含变化的字段）。"
            )
        user_prompt = user_prompt.replace("{current_profile}", current_profile)
        user_prompt = user_prompt.replace("{recent_conversations}", recent_conversations)

        try:
            response = await self.call_llm(
                user_prompt=user_prompt,
                system_prompt=system_prompt,
                response_format=self._get_incremental_schema(),
                stage="incremental_extract",
            )
            result = json.loads(response)
            if usage:
                usage.add_usage(
                    agent_name="profile_extractor_incremental",
                    model=self.get_model(),
                    system_prompt=system_prompt,
                    user_prompt=user_prompt,
                    response_text=response,
                )
            return result
        except (json.JSONDecodeError, Exception) as e:
            logger.warning("Incremental extraction failed: %s", e)
            return {}

    def _normalize_profile(self, raw: dict[str, Any]) -> dict[str, Any]:
        """Ensure all 6 dimensions exist with defaults."""
        empty = self._empty_profile()
        for key in empty:
            if key not in raw:
                raw[key] = empty[key]
            elif isinstance(raw[key], dict) and isinstance(empty[key], dict):
                for sub_key in empty[key]:
                    raw[key].setdefault(sub_key, empty[key][sub_key])
        return raw

    @staticmethod
    def _empty_profile() -> dict[str, Any]:
        return {
            "background": {"grade": "", "major": "", "school_tier": ""},
            "academic_status": {"gpa_rank": "", "cet_level": "", "current_focus": ""},
            "learning_style": {
                "primary": "",
                "secondary": "",
                "focus_duration": "",
                "preference": "",
            },
            "career_goal": {"direction": "", "target_school": "", "target_position": ""},
            "skill_stack": {
                "languages": [],
                "frameworks": [],
                "theory_mastered": [],
                "theory_learning": [],
            },
            "weakness": {"current": [], "mastered_recently": [], "source": ""},
        }

    @staticmethod
    def _fallback_cold_start_system() -> str:
        return (
            "你是学生画像分析专家。根据学生的问答记录，提取 6 维度结构化画像。\n"
            "维度：background（基础背景）、academic_status（学业状态）、"
            "learning_style（学习风格）、career_goal（发展规划）、"
            "skill_stack（技能栈）、weakness（动态薄弱点）。\n"
            "只输出 JSON，不要其他文字。"
        )

    @staticmethod
    def _fallback_incremental_system() -> str:
        return (
            "你是学生画像分析专家。分析学生的最近对话，提取画像的变化部分。\n"
            "规则：\n"
            "- 只输出有变化的字段，无变化则输出空对象 {}\n"
            "- 标量字段（background/academic/career）不更新\n"
            "- 判断真懂 vs 假懂：粘贴代码求解释=假懂；自己改代码遇到具体问题=在学习；"
            "正确处理边界=真懂\n"
            "- 不确定时默认标记为 learning\n"
            "- 只输出 JSON，不要其他文字"
        )

    async def process(self, *args, **kwargs) -> Any:
        """Required by BaseAgent abstract method."""
        return await self.extract_from_qa(*args, **kwargs)
