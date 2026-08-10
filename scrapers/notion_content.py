"""
Читання повного тексту сторінки Content Pulse (property body_for_data_analysis
АБО, якщо порожньо, блоки контенту сторінки - дайджести іноді тримають текст
в property, одиночні пости - тільки в блоках) + текстовий matcher для
зв'язування скрапнутого поста з відповідним Content Pulse item.

Matching: НЕ точний підрядок. Коли пост вже реально постять, текст іноді
трохи редагують порівняно з драфтом у Content Pulse, тому шукаємо
найкраще вікно всередині повного тексту кандидата (дайджест може містити
кілька постів одразу - "### Post 1 / Post 2 / ...") і рахуємо fuzzy-схожість
(difflib) того вікна з фрагментом скрапнутого поста. Поріг за замовчуванням
0.80 (80%).
"""

from __future__ import annotations

import difflib
import json
import re
import urllib.request
from pathlib import Path
from typing import Any

from notion_metrics import _request, NOTION_VERSION, API_BASE  # noqa: F401


def _rich_text_plain(rich_text: list[dict[str, Any]]) -> str:
    return "".join(t.get("plain_text", "") for t in rich_text or [])


def _block_text(block: dict[str, Any]) -> str:
    btype = block.get("type")
    payload = block.get(btype, {}) if btype else {}
    rich_text = payload.get("rich_text")
    if rich_text is not None:
        return _rich_text_plain(rich_text)
    return ""


def get_page_block_text(token: str, page_id: str) -> str:
    """Recursively concatenate plain text from a page's content blocks.

    One bad nested block (deleted, or not shared with the integration -
    seen in practice as a 404 object_not_found several levels deep) must
    not blow up the whole corpus build. Each subtree fetch is isolated:
    on error, that branch is skipped and everything else still gets
    collected."""
    lines: list[str] = []

    def walk(block_id: str) -> None:
        cursor = None
        while True:
            path = f"/blocks/{block_id}/children?page_size=100"
            if cursor:
                path += f"&start_cursor={cursor}"
            try:
                result = _request("GET", path, token)
            except Exception:
                return
            for block in result.get("results", []):
                text = _block_text(block)
                if text:
                    lines.append(text)
                if block.get("has_children"):
                    walk(block["id"])
            if result.get("has_more"):
                cursor = result["next_cursor"]
            else:
                break

    walk(page_id)
    return "\n".join(lines)


def get_page_full_text(token: str, page_id: str, body_for_data_analysis: str | None) -> str:
    """Block content is the source of truth: Notion's API truncates a
    single rich_text run at 2000 characters, so `body_for_data_analysis`
    silently cuts off multi-post digests partway through (confirmed: a
    4-post digest's property text ended mid-Post-3, dropping Post 4
    entirely, while the page's actual content blocks had the full text).
    The property is only a fallback for the rare page with no blocks at all."""
    block_text = get_page_block_text(token, page_id)
    if block_text.strip():
        return block_text
    return body_for_data_analysis or ""


_WS_RE = re.compile(r"\s+")
_MD_RE = re.compile(r"[*_`>#\[\]()]|<br\s*/?>|\\<br\\>|<empty-block/>", re.IGNORECASE)

# Typographic vs ASCII punctuation: Content Pulse drafts often use curly
# quotes/dashes while scraped platform text uses straight ASCII ones (or
# vice versa). Left uncorrected, a single differing apostrophe splits what
# should be one long matching run into short fragments and tanks the ratio.
_QUOTES_RE = re.compile(r"[‘’ʼ´]")
_DQUOTES_RE = re.compile(r"[“”]")
_DASHES_RE = re.compile(r"[–—]")


def normalize(text: str) -> str:
    text = _MD_RE.sub(" ", text)
    text = _QUOTES_RE.sub("'", text)
    text = _DQUOTES_RE.sub('"', text)
    text = _DASHES_RE.sub("-", text)
    text = _WS_RE.sub(" ", text)
    return text.strip().lower()


def snippet_for_matching(scraped_text: str, length: int = 180) -> str:
    """A distinctive prefix of the scraped post, skipping boilerplate."""
    norm = normalize(scraped_text)
    return norm[:length]


def _best_window_ratio(needle: str, hay: str, step: int = 12) -> float:
    """Fuzzy-match `needle` against the best-aligned window inside `hay`.
    `hay` is usually much longer than `needle` (a whole Content Pulse item,
    possibly a digest with several posts), so a plain SequenceMatcher ratio
    over the full strings would be meaningless - it needs a comparably
    sized window first.

    A single `find_longest_match` anchor is not reliable for this: a short
    incidental phrase shared with an EARLIER, unrelated post in the same
    digest can out-rank the true (longer, but not contiguous end-to-end)
    match and misplace the window entirely. A dense sliding scan is slower
    but doesn't have that failure mode - these corpora are small (tens of
    items, a couple thousand characters each), so the extra cost is trivial."""
    if not hay:
        return 0.0
    if len(hay) <= len(needle):
        return difflib.SequenceMatcher(None, needle, hay, autojunk=False).ratio()

    window_len = len(needle)
    matcher = difflib.SequenceMatcher(None, needle, "", autojunk=False)
    best = 0.0
    for start in range(0, len(hay) - window_len + 1, step):
        matcher.set_seq2(hay[start:start + window_len])
        ratio = matcher.quick_ratio()
        if ratio > best:
            real_ratio = matcher.ratio()
            if real_ratio > best:
                best = real_ratio
    return best


def load_corpus_cache(path: str) -> dict[str, dict]:
    """page_id -> {"url":..., "date":..., "text": normalized}. Content Pulse
    items rarely change after being posted, so caching their extracted text
    across runs avoids re-walking page blocks (slow) for thousands of items
    every time the backfill is re-run (e.g. once the X historical export
    finally arrives)."""
    p = Path(path)
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def save_corpus_cache(path: str, cache: dict[str, dict]) -> None:
    Path(path).write_text(json.dumps(cache, ensure_ascii=False, indent=2), encoding="utf-8")


def build_corpus(
    token: str,
    database_id: str,
    cache_path: str,
    filter_body: dict | None = None,
    page_size: int = 100,
) -> list[tuple[str, str, str]]:
    """Query a Content Pulse data source and return (page_id, date, normalized_text)
    triples, using/populating a persistent on-disk cache keyed by page_id."""
    cache = load_corpus_cache(cache_path)
    corpus: list[tuple[str, str, str]] = []
    new_count = 0

    cursor = None
    while True:
        body: dict = dict(filter_body or {})
        body["page_size"] = page_size
        if cursor:
            body["start_cursor"] = cursor
        result = _request("POST", f"/databases/{database_id}/query", token, body)

        for page in result.get("results", []):
            page_id = page["id"]
            props = page.get("properties", {})
            date_prop = (props.get("Date") or {}).get("date") or {}
            date_start = date_prop.get("start") or ""

            cached = cache.get(page_id)
            if cached is not None:
                corpus.append((page_id, cached.get("date", date_start), cached["text"]))
                continue

            body_prop = props.get("body_for_data_analysis", {})
            body_text = "".join(t.get("plain_text", "") for t in body_prop.get("rich_text", []))
            try:
                full_text = get_page_full_text(token, page_id, body_text)
            except Exception as exc:
                print(f"  [corpus] skipping text for {page_id}: {exc}")
                full_text = body_text or ""
            normalized = normalize(full_text)
            cache[page_id] = {"date": date_start, "text": normalized}
            corpus.append((page_id, date_start, normalized))
            new_count += 1
            if new_count % 25 == 0:
                save_corpus_cache(cache_path, cache)
                print(f"  [corpus] fetched {new_count} new pages so far...")

        if result.get("has_more"):
            cursor = result["next_cursor"]
        else:
            break

    if new_count:
        save_corpus_cache(cache_path, cache)
    return corpus


def find_matching_page(
    scraped_text: str,
    corpus: list[tuple[str, str]],
    threshold: float = 0.80,
    ambiguity_margin: float = 0.05,
) -> str | None:
    """corpus: list of (page_id, normalized_full_text). Returns the best
    match's page_id if its ratio clears `threshold` AND is clearly ahead of
    the runner-up (by at least `ambiguity_margin`) - two close scores above
    threshold means two candidates could plausibly be it, so we skip linking
    rather than risk attaching metrics to the wrong Content Pulse item."""
    needle = snippet_for_matching(scraped_text)
    if len(needle) < 20:
        return None

    best_id, best_ratio = None, 0.0
    second_ratio = 0.0
    for page_id, hay in corpus:
        ratio = _best_window_ratio(needle, hay)
        if ratio > best_ratio:
            best_id, best_ratio, second_ratio = page_id, ratio, best_ratio
        elif ratio > second_ratio:
            second_ratio = ratio

    if best_ratio < threshold:
        return None
    if second_ratio >= threshold and (best_ratio - second_ratio) < ambiguity_margin:
        return None
    return best_id
