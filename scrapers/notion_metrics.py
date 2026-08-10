"""
Upsert-логіка для запису метрик постів (FB/X) у Notion Content Pulse.

Апсерт відбувається по властивості "Post URL":
  - якщо сторінка з таким Post URL вже існує -> оновлюємо лише метрики
    відповідної платформи (FB Likes/Comments/Shares або X Likes/Comments/
    Retweets/Views + <platform> metrics updated), інші поля не чіпаємо.
    Один і той самий контент може бути одночасно і в FB, і в X - це ЗАВЖДИ
    два різні Post URL, тому це два різні рядки, кожен зі своїм набором
    платформо-специфічних колонок;
  - якщо не існує -> створюємо нову сторінку (органічний пост поза pipeline)
    зі Status="Posted", Channel=[platform], Date, Text, Post URL і метриками.

Використовує сирий Notion REST API (без MCP) - саме так це працюватиме
у headless GitHub Actions.

ВАЖЛИВО: Notion-пошук (database query по URL-filter) виявився eventual-
consistent і подекуди просто флакі - навіть через хвилини після створення
сторінки фільтр іноді не знаходить її. Тому ніколи не покладаємось лише на
find_page_by_url; передавайте `index` (post_url -> page_id, notion_url_index.json)
в upsert_post_metrics, він завжди перевіряється першим.

Потребує в оточенні (.env або GitHub Secrets):
  NOTION_TOKEN
  NOTION_DATABASE_ID
"""

from __future__ import annotations

import json
import os
import time
import urllib.request
import urllib.error
from dataclasses import dataclass
from pathlib import Path
from typing import Any

NOTION_VERSION = "2022-06-28"
API_BASE = "https://api.notion.com/v1"


def load_env_file(path: str = ".env") -> None:
    """Мінімальний .env-лоадер, щоб не тягнути залежність python-dotenv."""
    p = Path(path)
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


@dataclass
class PostMetrics:
    platform: str          # "FB" or "X"
    post_url: str
    text: str
    date_iso: str           # ISO date/datetime of the post itself
    likes: int | None = None
    comments: int | None = None
    shares: int | None = None   # FB shares / X retweets
    views: int | None = None    # X impressions only - FB has no views field at all


class NotionError(RuntimeError):
    pass


def _request(method: str, path: str, token: str, body: dict[str, Any] | None = None) -> dict[str, Any]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urllib.request.Request(
        f"{API_BASE}{path}",
        data=data,
        method=method,
        headers={
            "Authorization": f"Bearer {token}",
            "Notion-Version": NOTION_VERSION,
            "Content-Type": "application/json",
        },
    )
    last_error: Exception | None = None
    for attempt in range(5):
        try:
            with urllib.request.urlopen(req, timeout=30) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            payload = e.read().decode("utf-8")
            if e.code == 429:
                retry_after = float(e.headers.get("Retry-After", "1"))
                time.sleep(retry_after)
                last_error = NotionError(f"429 rate limited: {payload}")
                continue
            raise NotionError(f"Notion API {e.code}: {payload}") from e
        except (urllib.error.URLError, ConnectionError, TimeoutError) as e:
            last_error = e
            time.sleep(1.5 * (attempt + 1))
    raise NotionError(f"Notion API request failed after retries: {last_error}")


def load_index(path: str | Path) -> dict[str, str]:
    """post_url -> notion_page_id local cache. Avoids relying on Notion's
    search index, which lags right after a page is created (observed:
    querying a just-created page by URL can still return no results for a
    few seconds, which would otherwise create duplicate pages on rerun)."""
    p = Path(path)
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def save_index(path: str | Path, index: dict[str, str]) -> None:
    Path(path).write_text(json.dumps(index, ensure_ascii=False, indent=2), encoding="utf-8")


def find_page_by_url(database_id: str, token: str, post_url: str) -> str | None:
    body = {
        "filter": {
            "property": "Post URL",
            "url": {"equals": post_url},
        },
        "page_size": 1,
    }
    result = _request("POST", f"/databases/{database_id}/query", token, body)
    results = result.get("results", [])
    return results[0]["id"] if results else None


def _metrics_properties(m: PostMetrics, now_iso: str) -> dict[str, Any]:
    prefix = "FB" if m.platform == "FB" else "X"
    props: dict[str, Any] = {
        f"{prefix} metrics updated": {"date": {"start": now_iso}},
    }
    if m.likes is not None:
        props[f"{prefix} Likes"] = {"number": m.likes}
    if m.comments is not None:
        props[f"{prefix} Comments"] = {"number": m.comments}
    if m.shares is not None:
        props[f"{prefix} {'Shares' if prefix == 'FB' else 'Retweets'}"] = {"number": m.shares}
    if m.views is not None and prefix == "X":
        props["X Views"] = {"number": m.views}
    return props


def _new_page_properties(m: PostMetrics, now_iso: str) -> dict[str, Any]:
    props = _metrics_properties(m, now_iso)
    props.update({
        "": {"title": [{"text": {"content": m.text[:200] or m.post_url}}]},
        "Post URL": {"url": m.post_url},
        "Channel": {"multi_select": [{"name": m.platform}]},
        "Date": {"date": {"start": m.date_iso}},
        "Text": {"rich_text": [{"text": {"content": m.text[:2000]}}]},
        "Status": {"status": {"name": "Posted"}},
    })
    return props


def upsert_post_metrics(
    database_id: str,
    token: str,
    metrics: PostMetrics,
    now_iso: str,
    dry_run: bool = False,
    index: dict[str, str] | None = None,
) -> str:
    """Returns 'updated' / 'created' / 'dry-run-updated' / 'dry-run-created'.

    If `index` (post_url -> page_id) is given, it is checked/updated in
    place and trusted over Notion's own search (see load_index docstring).
    """
    page_id = index.get(metrics.post_url) if index is not None else None
    if page_id is None:
        page_id = find_page_by_url(database_id, token, metrics.post_url)

    if page_id:
        if dry_run:
            return "dry-run-updated"
        _request("PATCH", f"/pages/{page_id}", token, {"properties": _metrics_properties(metrics, now_iso)})
        if index is not None:
            index[metrics.post_url] = page_id
        return "updated"

    if dry_run:
        return "dry-run-created"
    created = _request(
        "POST",
        "/pages",
        token,
        {"parent": {"database_id": database_id}, "properties": _new_page_properties(metrics, now_iso)},
    )
    if index is not None:
        index[metrics.post_url] = created["id"]
    return "created"
