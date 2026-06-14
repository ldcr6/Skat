"""Assessment storage — SQLite-backed learning assessment management."""

from __future__ import annotations

import asyncio
import json
import logging
import time
import uuid
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any

from skat.services.path_service import get_path_service

logger = logging.getLogger(__name__)


@dataclass
class AssessmentQuestion:
    id: str
    assessment_id: str
    quiz_content: str = ""
    seq_order: int = 0
    user_answer: str = ""
    is_correct: int = 0
    score: float = 0.0
    ai_feedback: str = ""

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "assessment_id": self.assessment_id,
            "quiz_content": self.quiz_content,
            "seq_order": self.seq_order,
            "user_answer": self.user_answer,
            "is_correct": self.is_correct,
            "score": self.score,
            "ai_feedback": self.ai_feedback,
        }


@dataclass
class Assessment:
    id: str
    assessment_type: str = "formative"  # diagnostic / formative / summative
    status: str = "in_progress"
    total_score: float = 0.0
    ability_json: str = "{}"
    weak_points: str = "[]"
    ai_analysis: str = ""
    questions: list[AssessmentQuestion] = field(default_factory=list)
    started_at: float = field(default_factory=time.time)
    completed_at: float | None = None

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "assessment_type": self.assessment_type,
            "status": self.status,
            "total_score": self.total_score,
            "ability_json": json.loads(self.ability_json) if self.ability_json else {},
            "weak_points": json.loads(self.weak_points) if self.weak_points else [],
            "ai_analysis": self.ai_analysis,
            "questions": [q.to_dict() for q in self.questions],
            "started_at": self.started_at,
            "completed_at": self.completed_at,
        }


class AssessmentStore:
    """SQLite-backed assessment storage."""

    def __init__(self, db_path: Path | None = None) -> None:
        path_service = get_path_service()
        self.db_path = db_path or path_service.get_chat_history_db()
        self._lock = asyncio.Lock()
        self._ensure_tables()

    def _connect(self):
        import sqlite3

        conn = sqlite3.connect(str(self.db_path))
        conn.row_factory = sqlite3.Row
        return conn

    def _ensure_tables(self) -> None:
        conn = self._connect()
        try:
            conn.executescript("""
                CREATE TABLE IF NOT EXISTS assessment (
                    id TEXT PRIMARY KEY,
                    assessment_type TEXT DEFAULT 'formative',
                    status TEXT DEFAULT 'in_progress',
                    total_score REAL DEFAULT 0,
                    ability_json TEXT DEFAULT '{}',
                    weak_points TEXT DEFAULT '[]',
                    ai_analysis TEXT DEFAULT '',
                    started_at REAL,
                    completed_at REAL
                );
                CREATE TABLE IF NOT EXISTS assessment_question (
                    id TEXT PRIMARY KEY,
                    assessment_id TEXT NOT NULL,
                    quiz_content TEXT DEFAULT '',
                    seq_order INTEGER DEFAULT 0,
                    user_answer TEXT DEFAULT '',
                    is_correct INTEGER DEFAULT 0,
                    score REAL DEFAULT 0,
                    ai_feedback TEXT DEFAULT '',
                    FOREIGN KEY (assessment_id) REFERENCES assessment(id)
                );
            """)
            conn.commit()
        finally:
            conn.close()

    async def create_assessment(
        self, assessment_type: str = "formative"
    ) -> Assessment:
        now = time.time()
        assessment_id = uuid.uuid4().hex[:12]
        async with self._lock:
            conn = self._connect()
            try:
                conn.execute(
                    "INSERT INTO assessment (id, assessment_type, started_at) VALUES (?, ?, ?)",
                    (assessment_id, assessment_type, now),
                )
                conn.commit()
            finally:
                conn.close()
        return Assessment(id=assessment_id, assessment_type=assessment_type, started_at=now)

    async def add_question(
        self, assessment_id: str, quiz_content: str, seq_order: int
    ) -> AssessmentQuestion:
        q_id = uuid.uuid4().hex[:12]
        async with self._lock:
            conn = self._connect()
            try:
                conn.execute(
                    "INSERT INTO assessment_question (id, assessment_id, quiz_content, seq_order) "
                    "VALUES (?, ?, ?, ?)",
                    (q_id, assessment_id, quiz_content, seq_order),
                )
                conn.commit()
            finally:
                conn.close()
        return AssessmentQuestion(
            id=q_id,
            assessment_id=assessment_id,
            quiz_content=quiz_content,
            seq_order=seq_order,
        )

    async def submit_answer(
        self,
        question_id: str,
        user_answer: str,
        is_correct: bool,
        score: float,
        ai_feedback: str,
    ) -> None:
        async with self._lock:
            conn = self._connect()
            try:
                conn.execute(
                    "UPDATE assessment_question SET user_answer=?, is_correct=?, score=?, ai_feedback=? "
                    "WHERE id=?",
                    (user_answer, int(is_correct), score, ai_feedback, question_id),
                )
                conn.commit()
            finally:
                conn.close()

    async def complete_assessment(
        self,
        assessment_id: str,
        total_score: float,
        ability_json: dict,
        weak_points: list,
        ai_analysis: str,
    ) -> None:
        async with self._lock:
            conn = self._connect()
            try:
                conn.execute(
                    "UPDATE assessment SET status='completed', total_score=?, ability_json=?, "
                    "weak_points=?, ai_analysis=?, completed_at=? WHERE id=?",
                    (
                        total_score,
                        json.dumps(ability_json, ensure_ascii=False),
                        json.dumps(weak_points, ensure_ascii=False),
                        ai_analysis,
                        time.time(),
                        assessment_id,
                    ),
                )
                conn.commit()
            finally:
                conn.close()

    async def get_assessment(self, assessment_id: str) -> Assessment | None:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT * FROM assessment WHERE id = ?", (assessment_id,)
            ).fetchone()
            if not row:
                return None
            q_rows = conn.execute(
                "SELECT * FROM assessment_question WHERE assessment_id = ? ORDER BY seq_order",
                (assessment_id,),
            ).fetchall()
            questions = [
                AssessmentQuestion(
                    id=r["id"],
                    assessment_id=r["assessment_id"],
                    quiz_content=r["quiz_content"],
                    seq_order=r["seq_order"],
                    user_answer=r["user_answer"],
                    is_correct=r["is_correct"],
                    score=r["score"],
                    ai_feedback=r["ai_feedback"],
                )
                for r in q_rows
            ]
            return Assessment(
                id=row["id"],
                assessment_type=row["assessment_type"],
                status=row["status"],
                total_score=row["total_score"],
                ability_json=row["ability_json"],
                weak_points=row["weak_points"],
                ai_analysis=row["ai_analysis"],
                questions=questions,
                started_at=row["started_at"],
                completed_at=row["completed_at"],
            )
        finally:
            conn.close()

    async def list_assessments(self) -> list[Assessment]:
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM assessment ORDER BY started_at DESC"
            ).fetchall()
            return [
                Assessment(
                    id=r["id"],
                    assessment_type=r["assessment_type"],
                    status=r["status"],
                    total_score=r["total_score"],
                    ability_json=r["ability_json"],
                    weak_points=r["weak_points"],
                    ai_analysis=r["ai_analysis"],
                    started_at=r["started_at"],
                    completed_at=r["completed_at"],
                )
                for r in rows
            ]
        finally:
            conn.close()


_singleton: AssessmentStore | None = None


def get_assessment_store() -> AssessmentStore:
    global _singleton
    if _singleton is None:
        _singleton = AssessmentStore()
    return _singleton
