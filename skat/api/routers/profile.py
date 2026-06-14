"""Profile API router — CRUD for student learning profile."""

from __future__ import annotations

from fastapi import APIRouter, HTTPException
from pydantic import BaseModel

router = APIRouter()


class ProfileUpdate(BaseModel):
    """Partial profile update — only set fields you want to change."""

    grade: str | None = None
    major: str | None = None
    school_tier: str | None = None
    gpa_rank: str | None = None
    direction: str | None = None
    target_school: str | None = None
    target_position: str | None = None
    learning_style_primary: str | None = None
    weakness_current: list[str] | None = None
    weakness_mastered: list[str] | None = None


@router.get("/profile")
async def get_profile():
    """Read current student profile from L3 Memory."""
    from skat.services.memory import get_memory_store

    store = get_memory_store()
    raw = store.read_raw("L3", "profile")
    return {"profile_text": raw, "exists": bool(raw.strip())}


@router.post("/profile/update")
async def update_profile(update: ProfileUpdate):
    """Manually update specific profile fields."""
    from skat.capabilities.profile import _profile_to_markdown
    from skat.services.memory import get_memory_store

    store = get_memory_store()
    raw = store.read_raw("L3", "profile")

    # Parse existing profile from markdown
    existing = _parse_profile_markdown(raw)

    # Apply updates
    update_dict = update.model_dump(exclude_none=True)

    field_map = {
        "grade": ("年级", "background"),
        "major": ("专业", "background"),
        "school_tier": ("学校层级", "background"),
        "gpa_rank": ("成绩排名", "academic"),
        "direction": ("学习目标", "career"),
        "target_school": ("目标学校", "career"),
        "target_position": ("目标岗位", "career"),
        "learning_style_primary": ("学习风格", "style"),
    }

    for field_key, (cn_label, _category) in field_map.items():
        if field_key in update_dict:
            existing[cn_label] = update_dict[field_key]

    if "weakness_current" in update_dict:
        existing["薄弱知识点"] = ", ".join(update_dict["weakness_current"])
    if "weakness_mastered" in update_dict:
        existing["最近掌握"] = ", ".join(update_dict["weakness_mastered"])

    # Rebuild markdown
    lines = ["# Student Profile", ""]
    for cn_key, cn_val in existing.items():
        lines.append(f"- **{cn_key}**: {cn_val}")
    lines.append("")
    md = "\n".join(lines)

    await store.overwrite_doc("L3", "profile", md)
    return {"status": "ok", "profile_text": md}


def _parse_profile_markdown(raw: str) -> dict[str, str]:
    """Parse profile markdown into a simple key-value dict."""
    existing: dict[str, str] = {}
    if not raw.strip():
        return existing
    for line in raw.splitlines():
        if line.startswith("- **") and "**: " in line:
            key_part, _, val_part = line.partition("**: ")
            key = key_part.replace("- **", "").strip()
            val = val_part.strip()
            if key and val:
                existing[key] = val
    return existing
