"""AssessmentEvaluator — LLM-based question generation and answer evaluation.

Generates diagnostic questions from the student profile and evaluates answers
with detailed feedback.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from skat.agents.base_agent import BaseAgent

logger = logging.getLogger(__name__)

QUESTION_GEN_PROMPT = """你是一个教育测评专家。根据学生画像和指定主题，生成高质量的测评题目。

规则：
1. 生成指定数量的题目
2. 题型混合：选择题、填空题、简答题
3. 难度根据学生知识水平调整
4. 重点关注学生的薄弱知识点
5. 只输出 JSON 数组

输出格式：
[
  {
    "type": "选择题",
    "question": "题目内容",
    "options": ["A. 选项1", "B. 选项2", "C. 选项3", "D. 选项4"],
    "answer": "A",
    "explanation": "解析",
    "topic": "知识点",
    "difficulty": "easy/medium/hard"
  },
  {
    "type": "填空题",
    "question": "题目内容（用___表示空格）",
    "answer": "正确答案",
    "explanation": "解析",
    "topic": "知识点",
    "difficulty": "medium"
  },
  {
    "type": "简答题",
    "question": "题目内容",
    "answer": "参考答案",
    "explanation": "解析",
    "topic": "知识点",
    "difficulty": "hard"
  }
]"""

EVALUATE_PROMPT = """你是一个教育评估专家。评估学生的答案，给出评分和详细反馈。

对每道题：
1. 判断是否正确（选择题/填空题严格匹配，简答题语义匹配）
2. 给出 0-10 分
3. 提供详细的反馈和改进建议

输出 JSON：
{
  "results": [
    {
      "question_index": 0,
      "is_correct": true,
      "score": 10,
      "feedback": "详细反馈"
    }
  ],
  "total_score": 85,
  "ability": {
    "知识点1": 90,
    "知识点2": 70
  },
  "weak_points": ["薄弱点1"],
  "analysis": "综合分析文本"
}"""


class QuestionGenerator(BaseAgent):
    """Generates assessment questions based on student profile."""

    def __init__(self, language: str = "zh", **kwargs):
        super().__init__(
            module_name="assessment",
            agent_name="question_generator",
            language=language,
            **kwargs,
        )

    async def generate(
        self,
        topic: str,
        num_questions: int,
        profile_text: str,
        usage: Any = None,
    ) -> list[dict[str, Any]]:
        user_prompt = f"""## 学生画像
{profile_text or "（无画像信息）"}

## 测评主题
{topic}

## 题目数量
{num_questions}

请生成题目。"""

        response_format = {
            "type": "json_schema",
            "json_schema": {
                "name": "assessment_questions",
                "schema": {
                    "type": "array",
                    "items": {
                        "type": "object",
                        "properties": {
                            "type": {"type": "string"},
                            "question": {"type": "string"},
                            "options": {"type": "array", "items": {"type": "string"}},
                            "answer": {"type": "string"},
                            "explanation": {"type": "string"},
                            "topic": {"type": "string"},
                            "difficulty": {"type": "string"},
                        },
                        "required": ["type", "question", "answer"],
                    },
                },
            },
        }

        try:
            response = await self.call_llm(
                user_prompt=user_prompt,
                system_prompt=QUESTION_GEN_PROMPT,
                response_format=response_format,
                stage="generate_questions",
            )
            result = json.loads(response)
            if usage:
                usage.add_usage(
                    agent_name="question_generator",
                    model=self.get_model(),
                    system_prompt=QUESTION_GEN_PROMPT,
                    user_prompt=user_prompt,
                    response_text=response,
                )
            return result if isinstance(result, list) else []
        except (json.JSONDecodeError, Exception) as e:
            logger.warning("Question generation failed: %s", e)
            return []

    async def process(self, *args, **kwargs) -> Any:
        return await self.generate(*args, **kwargs)


class AnswerEvaluator(BaseAgent):
    """Evaluates student answers and generates feedback."""

    def __init__(self, language: str = "zh", **kwargs):
        super().__init__(
            module_name="assessment",
            agent_name="answer_evaluator",
            language=language,
            **kwargs,
        )

    async def evaluate(
        self,
        questions: list[dict[str, Any]],
        answers: list[str],
        usage: Any = None,
    ) -> dict[str, Any]:
        qa_pairs = []
        for i, (q, a) in enumerate(zip(questions, answers)):
            qa_pairs.append(
                f"题目{i + 1}（{q.get('type', '未知')}）：{q.get('question', '')}\n"
                f"参考答案：{q.get('answer', '')}\n"
                f"学生答案：{a}"
            )

        user_prompt = "\n\n".join(qa_pairs)

        response_format = {
            "type": "json_schema",
            "json_schema": {
                "name": "evaluation_result",
                "schema": {
                    "type": "object",
                    "properties": {
                        "results": {
                            "type": "array",
                            "items": {
                                "type": "object",
                                "properties": {
                                    "question_index": {"type": "integer"},
                                    "is_correct": {"type": "boolean"},
                                    "score": {"type": "number"},
                                    "feedback": {"type": "string"},
                                },
                            },
                        },
                        "total_score": {"type": "number"},
                        "ability": {"type": "object"},
                        "weak_points": {"type": "array", "items": {"type": "string"}},
                        "analysis": {"type": "string"},
                    },
                    "required": ["results", "total_score", "analysis"],
                },
            },
        }

        try:
            response = await self.call_llm(
                user_prompt=user_prompt,
                system_prompt=EVALUATE_PROMPT,
                response_format=response_format,
                stage="evaluate_answers",
            )
            result = json.loads(response)
            if usage:
                usage.add_usage(
                    agent_name="answer_evaluator",
                    model=self.get_model(),
                    system_prompt=EVALUATE_PROMPT,
                    user_prompt=user_prompt,
                    response_text=response,
                )
            return result
        except (json.JSONDecodeError, Exception) as e:
            logger.warning("Answer evaluation failed: %s", e)
            return {
                "results": [],
                "total_score": 0,
                "analysis": "评估失败，请重试。",
            }

    async def process(self, *args, **kwargs) -> Any:
        return await self.evaluate(*args, **kwargs)
