"""Learning Path API router — CRUD for learning paths and nodes."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class NodeStatusUpdate(BaseModel):
    status: str  # pending / in_progress / completed


@router.get("/learning-path/active")
async def get_active_path():
    """Get the currently active learning path."""
    from skat.services.learning_path import get_learning_path_store

    store = get_learning_path_store()
    path = await store.get_active_path()
    if not path:
        return {"path": None}
    return {"path": path.to_dict()}


@router.get("/learning-path/list")
async def list_paths():
    """List all learning paths."""
    from skat.services.learning_path import get_learning_path_store

    store = get_learning_path_store()
    paths = await store.list_paths()
    return {"paths": [p.to_dict() for p in paths]}


@router.get("/learning-path/{path_id}")
async def get_path(path_id: str):
    """Get a specific learning path with all nodes."""
    from skat.services.learning_path import get_learning_path_store

    store = get_learning_path_store()
    path = await store.get_path(path_id)
    if not path:
        raise HTTPException(status_code=404, detail="Path not found")
    return {"path": path.to_dict()}


@router.put("/learning-path/node/{node_id}/status")
async def update_node_status(node_id: str, update: NodeStatusUpdate):
    """Update the status of a learning path node."""
    from skat.services.learning_path import get_learning_path_store

    if update.status not in ("pending", "in_progress", "completed"):
        raise HTTPException(status_code=400, detail="Invalid status")

    store = get_learning_path_store()
    ok = await store.update_node_status(node_id, update.status)
    if not ok:
        raise HTTPException(status_code=404, detail="Node not found")
    return {"status": "ok"}
