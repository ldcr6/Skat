"""Learning path storage — SQLite-backed learning path and node management."""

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
class PathNode:
    id: str
    path_id: str
    title: str
    description: str
    seq_order: int
    status: str = "pending"  # pending / in_progress / completed
    estimated_days: int = 7
    knowledge_base: str = ""
    resources: dict[str, Any] = field(default_factory=dict)
    created_at: float = field(default_factory=time.time)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "path_id": self.path_id,
            "title": self.title,
            "description": self.description,
            "seq_order": self.seq_order,
            "status": self.status,
            "estimated_days": self.estimated_days,
            "knowledge_base": self.knowledge_base,
            "resources": self.resources,
            "created_at": self.created_at,
        }


@dataclass
class LearningPath:
    id: str
    title: str
    goal: str
    profile_snapshot: str = ""
    status: str = "active"
    nodes: list[PathNode] = field(default_factory=list)
    created_at: float = field(default_factory=time.time)
    updated_at: float = field(default_factory=time.time)

    def to_dict(self) -> dict[str, Any]:
        return {
            "id": self.id,
            "title": self.title,
            "goal": self.goal,
            "profile_snapshot": self.profile_snapshot,
            "status": self.status,
            "nodes": [n.to_dict() for n in self.nodes],
            "created_at": self.created_at,
            "updated_at": self.updated_at,
        }


class LearningPathStore:
    """SQLite-backed learning path storage."""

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
                CREATE TABLE IF NOT EXISTS learning_path (
                    id TEXT PRIMARY KEY,
                    title TEXT NOT NULL,
                    goal TEXT DEFAULT '',
                    profile_snapshot TEXT DEFAULT '',
                    status TEXT DEFAULT 'active',
                    created_at REAL,
                    updated_at REAL
                );
                CREATE TABLE IF NOT EXISTS path_node (
                    id TEXT PRIMARY KEY,
                    path_id TEXT NOT NULL,
                    title TEXT NOT NULL,
                    description TEXT DEFAULT '',
                    seq_order INTEGER DEFAULT 0,
                    status TEXT DEFAULT 'pending',
                    estimated_days INTEGER DEFAULT 7,
                    knowledge_base TEXT DEFAULT '',
                    resources TEXT DEFAULT '',
                    created_at REAL,
                    FOREIGN KEY (path_id) REFERENCES learning_path(id)
                );
            """)
            # Migrate older DBs created before the resources column existed.
            cols = {r["name"] for r in conn.execute("PRAGMA table_info(path_node)").fetchall()}
            if "resources" not in cols:
                conn.execute("ALTER TABLE path_node ADD COLUMN resources TEXT DEFAULT ''")
            conn.commit()
        finally:
            conn.close()

    @staticmethod
    def _row_to_node(r: Any) -> "PathNode":
        resources: dict[str, Any] = {}
        raw = r["resources"] if "resources" in r.keys() else ""
        if raw:
            try:
                parsed = json.loads(raw)
                if isinstance(parsed, dict):
                    resources = parsed
            except (json.JSONDecodeError, TypeError):
                resources = {}
        return PathNode(
            id=r["id"],
            path_id=r["path_id"],
            title=r["title"],
            description=r["description"],
            seq_order=r["seq_order"],
            status=r["status"],
            estimated_days=r["estimated_days"],
            knowledge_base=r["knowledge_base"],
            resources=resources,
            created_at=r["created_at"],
        )

    async def create_path(
        self, title: str, goal: str, profile_snapshot: str, nodes: list[dict[str, Any]]
    ) -> LearningPath:
        now = time.time()
        path_id = uuid.uuid4().hex[:12]
        async with self._lock:
            conn = self._connect()
            try:
                conn.execute(
                    "INSERT INTO learning_path (id, title, goal, profile_snapshot, created_at, updated_at) "
                    "VALUES (?, ?, ?, ?, ?, ?)",
                    (path_id, title, goal, profile_snapshot, now, now),
                )
                path_nodes = []
                for i, node_data in enumerate(nodes):
                    node_id = uuid.uuid4().hex[:12]
                    resources = node_data.get("resources") or {}
                    conn.execute(
                        "INSERT INTO path_node (id, path_id, title, description, seq_order, "
                        "estimated_days, knowledge_base, resources, created_at) "
                        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (
                            node_id,
                            path_id,
                            node_data.get("title", ""),
                            node_data.get("description", ""),
                            i,
                            node_data.get("estimated_days", 7),
                            node_data.get("knowledge_base", ""),
                            json.dumps(resources, ensure_ascii=False) if resources else "",
                            now,
                        ),
                    )
                    path_nodes.append(
                        PathNode(
                            id=node_id,
                            path_id=path_id,
                            title=node_data.get("title", ""),
                            description=node_data.get("description", ""),
                            seq_order=i,
                            estimated_days=node_data.get("estimated_days", 7),
                            knowledge_base=node_data.get("knowledge_base", ""),
                            resources=resources,
                            created_at=now,
                        )
                    )
                conn.commit()
            finally:
                conn.close()

        return LearningPath(
            id=path_id,
            title=title,
            goal=goal,
            profile_snapshot=profile_snapshot,
            nodes=path_nodes,
            created_at=now,
            updated_at=now,
        )

    async def get_active_path(self) -> LearningPath | None:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT * FROM learning_path WHERE status = 'active' ORDER BY created_at DESC LIMIT 1"
            ).fetchone()
            if not row:
                return None
            nodes_rows = conn.execute(
                "SELECT * FROM path_node WHERE path_id = ? ORDER BY seq_order",
                (row["id"],),
            ).fetchall()
            nodes = [self._row_to_node(r) for r in nodes_rows]
            return LearningPath(
                id=row["id"],
                title=row["title"],
                goal=row["goal"],
                profile_snapshot=row["profile_snapshot"],
                status=row["status"],
                nodes=nodes,
                created_at=row["created_at"],
                updated_at=row["updated_at"],
            )
        finally:
            conn.close()

    async def get_path(self, path_id: str) -> LearningPath | None:
        conn = self._connect()
        try:
            row = conn.execute(
                "SELECT * FROM learning_path WHERE id = ?", (path_id,)
            ).fetchone()
            if not row:
                return None
            nodes_rows = conn.execute(
                "SELECT * FROM path_node WHERE path_id = ? ORDER BY seq_order",
                (path_id,),
            ).fetchall()
            nodes = [self._row_to_node(r) for r in nodes_rows]
            return LearningPath(
                id=row["id"],
                title=row["title"],
                goal=row["goal"],
                profile_snapshot=row["profile_snapshot"],
                status=row["status"],
                nodes=nodes,
                created_at=row["created_at"],
                updated_at=row["updated_at"],
            )
        finally:
            conn.close()

    async def update_node_status(self, node_id: str, status: str) -> bool:
        async with self._lock:
            conn = self._connect()
            try:
                cur = conn.execute(
                    "UPDATE path_node SET status = ? WHERE id = ?",
                    (status, node_id),
                )
                if cur.rowcount > 0:
                    # Update parent path's updated_at
                    row = conn.execute(
                        "SELECT path_id FROM path_node WHERE id = ?", (node_id,)
                    ).fetchone()
                    if row:
                        conn.execute(
                            "UPDATE learning_path SET updated_at = ? WHERE id = ?",
                            (time.time(), row["path_id"]),
                        )
                    conn.commit()
                    return True
                return False
            finally:
                conn.close()

    async def list_paths(self) -> list[LearningPath]:
        conn = self._connect()
        try:
            rows = conn.execute(
                "SELECT * FROM learning_path ORDER BY created_at DESC"
            ).fetchall()
            paths = []
            for row in rows:
                nodes_rows = conn.execute(
                    "SELECT * FROM path_node WHERE path_id = ? ORDER BY seq_order",
                    (row["id"],),
                ).fetchall()
                nodes = [self._row_to_node(r) for r in nodes_rows]
                paths.append(
                    LearningPath(
                        id=row["id"],
                        title=row["title"],
                        goal=row["goal"],
                        profile_snapshot=row["profile_snapshot"],
                        status=row["status"],
                        nodes=nodes,
                        created_at=row["created_at"],
                        updated_at=row["updated_at"],
                    )
                )
            return paths
        finally:
            conn.close()


_singleton: LearningPathStore | None = None


def get_learning_path_store() -> LearningPathStore:
    global _singleton
    if _singleton is None:
        _singleton = LearningPathStore()
    return _singleton
