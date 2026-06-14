"""Shared language directives for prompt-driven LLM calls.

This helper centralizes the "stay in the requested language" instruction so
different modules can share the same behavior without depending on book-only
utilities.
"""

from __future__ import annotations

_LANGUAGE_LABELS: dict[str, str] = {
    "zh": "中文（简体）",
    "zh-cn": "中文（简体）",
    "zh-tw": "繁體中文",
    "en": "English",
    "ja": "日本語",
    "ko": "한국어",
    "es": "Español",
    "fr": "Français",
    "de": "Deutsch",
    "ru": "Русский",
    "pt": "Português",
    "it": "Italiano",
}


def normalize_language(language: str | None) -> str:
    return (language or "en").strip().lower() or "en"


def language_label(language: str | None) -> str:
    code = normalize_language(language)
    if code in _LANGUAGE_LABELS:
        return _LANGUAGE_LABELS[code]
    base = code.split("-", 1)[0]
    return _LANGUAGE_LABELS.get(base, language or "English")


def language_directive(language: str | None) -> str:
    """Return a strict reader-facing language instruction for prompts."""
    code = normalize_language(language)
    label = language_label(code)
    if code.startswith("zh"):
        return (
            "\n\n[语言要求 / Language] "
            f"请严格使用{label}撰写所有面向读者的文本（标题、正文、解释、提示、过渡句、"
            "题干、选项等），即使参考资料、JSON 字段名或英文术语出现在 prompt 中也"
            "不得切换语言；保留必要的专有名词原文（如人名、产品名、公式中的变量符号"
            f"等）即可，其余一律使用{label}。"
        )
    if code == "en":
        return (
            "\n\n[Language] Write ALL reader-facing text (titles, prose, "
            "explanations, hints, transitions, quiz stems, options, etc.) in "
            "English. Do NOT switch languages even if the source material, "
            "JSON keys, or examples in this prompt are in another language. "
            "Keep proper nouns (people, products, formula symbols) in their "
            "original form."
        )
    return (
        f"\n\n[Language] Write ALL reader-facing text strictly in {label}. "
        "Do NOT switch languages even if the source material, JSON keys, or "
        "examples in this prompt are in a different language. Keep proper "
        "nouns (people, products, formula symbols) in their original form."
    )


def append_language_directive(system_prompt: str | None, language: str | None) -> str:
    """Append the language directive to an existing system prompt."""
    base = (system_prompt or "").rstrip()
    directive = language_directive(language).strip()
    if not base:
        return directive
    return f"{base}\n\n{directive}"


# Modules whose LLM output includes user-facing deliverables (reports,
# diagrams, animations, edited documents) — always Simplified Chinese.
ARTIFACT_OUTPUT_MODULES = frozenset(
    {
        "visualize",
        "math_animator",
        "research",
        "book",
        "co_writer",
        "solve",
        "assessment",
    }
)


def is_artifact_output_module(module_name: str | None) -> bool:
    return (module_name or "").strip().lower() in ARTIFACT_OUTPUT_MODULES


def artifact_language_directive() -> str:
    """Force Simplified Chinese for all user-facing deliverables (always)."""
    return (
        "\n\n[交付物语言 / Deliverable language — 强制] "
        "所有面向用户的交付物必须全部使用简体中文，包括但不限于："
        "报告与文档正文、章节标题、引言与结论、列表与表格内容、"
        "测评反馈与建议、"
        "思维导图/Mermaid/流程图的节点标签与边说明、"
        "Chart.js/SVG/HTML 中的标题/图例/按钮/说明文字、"
        "Manim 动画中的 Text/字幕/解说文案。"
        "代码标识符、URL、API 名、JSON 字段名、数学符号与变量可保留原样；"
        "禁止将上述交付物正文写成英文或其他语言。"
    )


def append_artifact_language_directive(system_prompt: str | None) -> str:
    """Append the Chinese deliverable directive to a system prompt."""
    base = (system_prompt or "").rstrip()
    directive = artifact_language_directive().strip()
    if not base:
        return directive
    return f"{base}\n\n{directive}"


__all__ = [
    "ARTIFACT_OUTPUT_MODULES",
    "append_artifact_language_directive",
    "append_language_directive",
    "artifact_language_directive",
    "is_artifact_output_module",
    "language_directive",
    "language_label",
    "normalize_language",
]
