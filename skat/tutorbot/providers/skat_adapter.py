"""LLM provider adapter that reuses Skat's LLM configuration.

When TutorBot runs in-process inside the Skat server, this provider
reads api_key / model / base_url from Skat's unified config and
delegates to the appropriate provider (OpenAICompat or Anthropic).
"""

from __future__ import annotations

from typing import cast

from skat.services.llm.config import LLMConfig
from skat.tutorbot.providers.base import LLMProvider


def create_skat_provider(config: LLMConfig | None = None) -> LLMProvider:
    """Build a provider pre-configured from Skat's LLMConfig."""
    from skat.services.llm.provider_factory import get_runtime_provider

    return cast(LLMProvider, get_runtime_provider(config))
