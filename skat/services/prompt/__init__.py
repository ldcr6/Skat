"""
Prompt Service
==============

Unified prompt management for all Skat modules.

Usage:
    from skat.services.prompt import get_prompt_manager, PromptManager

    # Get singleton manager
    pm = get_prompt_manager()

    # Load prompts for an agent
    prompts = pm.load_prompts("solve", "solve_agent", language="en")

    # Get specific prompt
    system_prompt = pm.get_prompt(prompts, "system", "base")
"""

from .language import (
    ARTIFACT_OUTPUT_MODULES,
    append_artifact_language_directive,
    append_language_directive,
    artifact_language_directive,
    is_artifact_output_module,
    language_directive,
    language_label,
    normalize_language,
)
from .manager import PromptManager, get_prompt_manager

__all__ = [
    "ARTIFACT_OUTPUT_MODULES",
    "PromptManager",
    "append_artifact_language_directive",
    "append_language_directive",
    "artifact_language_directive",
    "get_prompt_manager",
    "is_artifact_output_module",
    "language_directive",
    "language_label",
    "normalize_language",
]
