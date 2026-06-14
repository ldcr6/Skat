"""PathPlanner — LLM-based personalized learning path generation.

Reads the student profile and generates a structured learning path
with ordered nodes, estimated durations, and associated resources.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from skat.agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)

PATH_PLANNING_PROMPT = """你是一个学习路径规划专家。根据学生画像和学习目标，规划一条个性化的学习路径。

规则：
1. 路径节点按先修关系排序
2. 每个节点包含：
   - title（中文节点标题）
   - description（中文描述）
   - estimated_days（预估天数）
   - knowledge_base（建议使用的知识库，可为空）
   - github_query（必填，英文，专用于 GitHub 仓库搜索：2-6 个英文词，写具体技术主题，可加 tutorial / awesome / course / handbook / examples 等；例如 "python data structures tutorial"、"system design interview awesome"。禁止中文、禁止政治/无关泛词）
3. 如果学生有薄弱点，将补弱节点放在前面
4. 根据学习风格调整节点描述（视觉型多建议图表，动手型多建议编码练习）
5. 总节点数 5-8 个（精炼优先，避免冗长）
6. 只输出 JSON 数组，不要其他文字

输出格式：
[
  {
    "title": "节点标题",
    "description": "节点描述",
    "estimated_days": 7,
    "knowledge_base": "",
    "github_query": "python data structures tutorial"
  }
]"""


class PathPlanner(BaseAgent):
    """LLM-based learning path planner."""

    def __init__(self, language: str = "zh", **kwargs):
        super().__init__(
            module_name="learning_path",
            agent_name="path_planner",
            language=language,
            **kwargs,
        )

    async def plan(
        self,
        goal: str,
        profile_text: str,
        knowledge_bases: list[str],
        usage: Any = None,
    ) -> list[dict[str, Any]]:
        """Generate a learning path from goal + profile."""

        kb_info = ""
        if knowledge_bases:
            kb_info = f"\n可用知识库：{', '.join(knowledge_bases)}"

        user_prompt = f"""## 学生画像
{profile_text or "（无画像信息）"}

## 学习目标
{goal}
{kb_info}

请规划学习路径，输出 JSON 数组。"""

        response_format = {
            "type": "json_schema",
            "json_schema": {
                "name": "learning_path_nodes",
                "schema": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "title": {"type": "string"},
                            "description": {"type": "string"},
                            "estimated_days": {"type": "integer"},
                            "knowledge_base": {"type": "string"},
                            "github_query": {"type": "string"},
                        },
                        "required": ["title", "description", "estimated_days", "github_query"],
                    },
                },
            },
        }

        try:
            response = await self.call_llm(
                user_prompt=user_prompt,
                system_prompt=PATH_PLANNING_PROMPT,
                response_format=response_format,
                stage="plan",
            )
            result = json.loads(response)
            if usage:
                usage.add_usage(
                    agent_name="path_planner",
                    model=self.get_model(),
                    system_prompt=PATH_PLANNING_PROMPT,
                    user_prompt=user_prompt,
                    response_text=response,
                )
            if isinstance(result, list):
                return result
            return []
        except (json.JSONDecodeError, Exception) as e:
            logger.warning("Path planning failed: %s", e)
            return []

    async def process(self, *args, **kwargs) -> Any:
        return await self.plan(*args, **kwargs)
