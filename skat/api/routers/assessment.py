"""Assessment API router — CRUD for learning assessments."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class AnswerSubmit(BaseModel):
    question_id: str
    user_answer: str
    is_correct: bool = False
    score: float = 0.0
    ai_feedback: str = ""


class AssessmentComplete(BaseModel):
    total_score: float
    ability_json: dict = {}
    weak_points: list[str] = []
    ai_analysis: str = ""


@router.get("/assessment/list")
async def list_assessments():
    """List all assessments."""
    from skat.services.assessment import get_assessment_store

    store = get_assessment_store()
    assessments = await store.list_assessments()
    return {"assessments": [a.to_dict() for a in assessments]}


@router.get("/assessment/{assessment_id}")
async def get_assessment(assessment_id: str):
    """Get a specific assessment with all questions."""
    from skat.services.assessment import get_assessment_store

    store = get_assessment_store()
    assessment = await store.get_assessment(assessment_id)
    if not assessment:
        raise HTTPException(status_code=404, detail="Assessment not found")
    return {"assessment": assessment.to_dict()}


@router.post("/assessment/{assessment_id}/submit")
async def submit_answer(assessment_id: str, answer: AnswerSubmit):
    """Submit an answer for a specific question."""
    from skat.services.assessment import get_assessment_store

    store = get_assessment_store()
    await store.submit_answer(
        question_id=answer.question_id,
        user_answer=answer.user_answer,
        is_correct=answer.is_correct,
        score=answer.score,
        ai_feedback=answer.ai_feedback,
    )
    return {"status": "ok"}


@router.post("/assessment/{assessment_id}/complete")
async def complete_assessment(assessment_id: str, data: AssessmentComplete):
    """Mark an assessment as completed with final results."""
    from skat.services.assessment import get_assessment_store

    store = get_assessment_store()
    await store.complete_assessment(
        assessment_id=assessment_id,
        total_score=data.total_score,
        ability_json=data.ability_json,
        weak_points=data.weak_points,
        ai_analysis=data.ai_analysis,
    )
    return {"status": "ok"}
