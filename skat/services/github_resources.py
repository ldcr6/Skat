"""GitHub-backed learning resource search.

Given a learning keyword, returns:

* ``repos``  — real GitHub repositories (project links) via the REST
  search API, sorted by stars.
* ``videos`` — deterministic video-search links (YouTube + Bilibili).
  GitHub does not host videos, so we surface ready-made search URLs that
  always resolve, with no extra API key required.

The GitHub token is resolved, in order, from:

1. ``SKAT_GITHUB_TOKEN`` / ``GITHUB_TOKEN`` environment variables.
2. ``data/user/settings/integrations.json`` → ``github_token``.

A token is *optional*: unauthenticated search still works (lower rate
limit). Every network failure degrades to empty lists — this helper
never raises, so path generation keeps working offline.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import Any
from urllib.parse import quote_plus

logger = logging.getLogger(__name__)

_API = "https://api.github.com/search/repositories"
_TIMEOUT_S = 12.0
_QUERY_STOPWORDS = frozenset(
    {
        "a",
        "an",
        "and",
        "awesome",
        "course",
        "data",
        "example",
        "examples",
        "for",
        "handbook",
        "in",
        "learn",
        "learning",
        "of",
        "python",
        "the",
        "tutorial",
        "tutorials",
        "with",
    }
)


def _query_tokens(keyword: str) -> set[str]:
    return {
        w.lower()
        for w in keyword.replace("-", " ").replace("_", " ").split()
        if len(w) > 2 and w.lower() not in _QUERY_STOPWORDS
    }


def _token_in_hay(token: str, hay: str) -> bool:
    return re.search(rf"\b{re.escape(token)}\b", hay) is not None


def _repo_item_matches(keyword: str, item: dict[str, Any]) -> bool:
    tokens = _query_tokens(keyword)
    if not tokens:
        return True
    name_hay = f"{item.get('name') or ''} {item.get('full_name') or ''}".lower()
    hay = " ".join(
        [
            name_hay,
            str(item.get("description") or ""),
        ]
    ).lower()
    if len(tokens) == 1:
        return _token_in_hay(next(iter(tokens)), name_hay)
    anchor = max(tokens, key=len)
    if not _token_in_hay(anchor, name_hay):
        return False
    hits = sum(1 for token in tokens if _token_in_hay(token, hay))
    return hits >= min(len(tokens), 2)


def _get_github_token() -> str:
    for env_key in ("SKAT_GITHUB_TOKEN", "GITHUB_TOKEN"):
        val = os.environ.get(env_key)
        if val and val.strip():
            return val.strip()
    try:
        from skat.services.path_service import get_path_service

        settings_file = get_path_service().get_settings_file("integrations.json")
        if settings_file.exists():
            data = json.loads(settings_file.read_text(encoding="utf-8"))
            token = data.get("github_token", "")
            if isinstance(token, str) and token.strip():
                return token.strip()
    except Exception:  # pragma: no cover — settings are best-effort
        pass
    return ""


def _video_links(keyword: str) -> list[dict[str, str]]:
    yt = quote_plus(f"{keyword} tutorial")
    bili = quote_plus(f"{keyword} 教程")
    return [
        {
            "title": f"YouTube：{keyword} 教程",
            "url": f"https://www.youtube.com/results?search_query={yt}",
            "platform": "youtube",
        },
        {
            "title": f"Bilibili：{keyword} 教程",
            "url": f"https://search.bilibili.com/all?keyword={bili}",
            "platform": "bilibili",
        },
    ]


def _mindmap_links(keyword: str) -> list[dict[str, str]]:
    """Deterministic mind-map resource links (no API key needed)."""
    mm = quote_plus(keyword)
    return [
        {
            "title": f"思维导图：{keyword}",
            "url": f"https://www.processon.com/search?q={mm}",
            "kind": "mindmap",
        },
        {
            "title": f"Markmap 在线脑图：{keyword}",
            "url": "https://markmap.js.org/repl",
            "kind": "mindmap",
        },
    ]


def _doc_links(keyword: str) -> list[dict[str, str]]:
    """Deterministic documentation / reading-material search links.

    These satisfy the "文件 / 文档" resource category. No API key needed;
    every URL always resolves to a live search page.
    """
    docs = quote_plus(f"{keyword} 官方文档")
    devdocs = quote_plus(keyword)
    zhihu = quote_plus(keyword)
    return [
        {
            "title": f"官方文档：{keyword}",
            "url": f"https://www.google.com/search?q={docs}",
            "kind": "doc",
        },
        {
            "title": f"DevDocs：{keyword}",
            "url": f"https://devdocs.io/#q={devdocs}",
            "kind": "doc",
        },
        {
            "title": f"知乎专栏：{keyword}",
            "url": f"https://www.zhihu.com/search?type=content&q={zhihu}",
            "kind": "doc",
        },
    ]


def base_resources(keyword: str) -> dict[str, list[dict[str, Any]]]:
    """Non-network resources (docs / videos / mind maps) for a keyword.

    Always succeeds — no network, no API key. ``repos`` starts empty and
    is enriched separately via :func:`search_github_repos`.
    """
    keyword = (keyword or "").strip()
    if not keyword:
        return {"repos": [], "videos": [], "docs": [], "mindmaps": []}
    return {
        "repos": [],
        "videos": _video_links(keyword),
        "docs": _doc_links(keyword),
        "mindmaps": _mindmap_links(keyword),
    }


def _build_github_search_query(keyword: str) -> str:
    """Turn a planner keyword into a GitHub repo search query."""
    keyword = " ".join((keyword or "").split())
    if not keyword:
        return ""
    lower = keyword.lower()
    parts: list[str] = [keyword]
    if "stars:" not in lower:
        parts.append("stars:>100")
    if "fork:" not in lower:
        parts.append("fork:false")
    if "archived:" not in lower:
        parts.append("archived:false")
    return " ".join(parts)


def _repo_from_item(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "name": item.get("full_name", ""),
        "url": item.get("html_url", ""),
        "description": (item.get("description") or "").strip(),
        "stars": item.get("stargazers_count", 0),
        "language": item.get("language") or "",
    }


def _collect_repos(items: list[dict[str, Any]], *, keyword: str, max_repos: int) -> list[dict[str, Any]]:
    repos: list[dict[str, Any]] = []
    for item in items:
        if len(repos) >= max_repos:
            break
        if not _repo_item_matches(keyword, item):
            continue
        repos.append(_repo_from_item(item))
    return repos


async def search_github_repos(keyword: str, *, max_repos: int = 3) -> list[dict[str, Any]]:
    """Return GitHub repositories for ``keyword`` (project + code links).

    Never raises — on any network/runtime failure returns an empty list.
    """
    keyword = (keyword or "").strip()
    if not keyword:
        return []
    query = _build_github_search_query(keyword)
    repos: list[dict[str, Any]] = []
    try:
        import httpx

        headers = {
            "Accept": "application/vnd.github+json",
            "X-GitHub-Api-Version": "2022-11-28",
        }
        token = _get_github_token()
        if token:
            headers["Authorization"] = f"Bearer {token}"

        params: dict[str, str] = {
            "q": query,
            "per_page": str(max(10, min(max_repos * 5, 30))),
        }
        async with httpx.AsyncClient(timeout=_TIMEOUT_S) as client:
            resp = await client.get(_API, headers=headers, params=params)
            resp.raise_for_status()
            repos = _collect_repos(
                resp.json().get("items", []),
                keyword=keyword,
                max_repos=max_repos,
            )
        if not repos:
            logger.info("GitHub search retry with stars sort for %r", keyword)
            params["sort"] = "stars"
            params["order"] = "desc"
            async with httpx.AsyncClient(timeout=_TIMEOUT_S) as client:
                resp = await client.get(_API, headers=headers, params=params)
                resp.raise_for_status()
                repos = _collect_repos(
                    resp.json().get("items", []),
                    keyword=keyword,
                    max_repos=max_repos,
                )
        if not repos and query != keyword:
            logger.info("GitHub search retry without filters for %r", keyword)
            params = {"q": keyword, "per_page": str(max(10, min(max_repos * 5, 30)))}
            async with httpx.AsyncClient(timeout=_TIMEOUT_S) as client:
                resp = await client.get(_API, headers=headers, params=params)
                resp.raise_for_status()
                repos = _collect_repos(
                    resp.json().get("items", []),
                    keyword=keyword,
                    max_repos=max_repos,
                )
    except Exception as exc:  # pragma: no cover — network/runtime guard
        logger.warning("GitHub repo search failed for %r (q=%r): %s", keyword, query, exc)
    return repos


async def search_learning_resources(
    keyword: str,
    *,
    max_repos: int = 3,
) -> dict[str, list[dict[str, Any]]]:
    """Return ``{"repos", "videos", "docs", "mindmaps"}`` for a keyword.

    Always returns a dict; on any failure ``repos`` is empty while the
    non-network categories stay populated.
    """
    out = base_resources(keyword)
    out["repos"] = await search_github_repos(keyword, max_repos=max_repos)
    return out


__all__ = ["search_learning_resources", "base_resources", "search_github_repos", "_build_github_search_query"]
