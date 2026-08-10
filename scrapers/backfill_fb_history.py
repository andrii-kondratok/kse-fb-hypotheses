"""
Одноразовий (але безпечно повторюваний) бекфіл історичних FB-постів
(all_posts.csv, ~4000 рядків, 2022-2026) у ПРОДАКШН базу Post Metrics.

Матчинг проти Content Pulse обмежений:
  - тільки items з Channel, що містить "FB" (~2600 замість 8181 - решта
    не FB, або взагалі не про пости, що постились);
  - тільки items з датою в межах +/-3 днів від дати історичного поста
    (Content Pulse існує лише з 2025-03-23, тому пости старіші за це
    ніколи не знайдуть пари - це очікувано, база "нова").

Корпус кешується на диску (content_pulse_corpus_cache_fb.json) - повторний
запуск (наприклад, коли нарешті прийдуть дані твіттера від друга) не буде
заново вичитувати блоки контенту для вже відомих сторінок.

Апсерт резюмований через notion_url_index_prod_fb.json - перерваний або
повторний запуск не дублює вже завантажені пости.

Запуск:
    python backfill_fb_history.py --input all_posts.csv
    python backfill_fb_history.py --input all_posts.csv --dry-run --limit 20
"""

from __future__ import annotations

import argparse
import csv
import re
from datetime import datetime, timedelta, timezone
from pathlib import Path

import notion_metrics as nm
import notion_content as nc

CONTENT_PULSE_PROD_DB = "bd9d1fbd7688825d84d58102fcb47d15"
POST_METRICS_PROD_DB = "570dde03224a4f178fd3bbab048e8ca0"
CORPUS_CACHE_PATH = Path(__file__).with_name("content_pulse_corpus_cache_fb.json")
INDEX_PATH = Path(__file__).with_name("notion_url_index_prod_fb.json")

DATE_WINDOW_DAYS = 3


def to_int(value: str) -> int | None:
    """all_posts.csv mixes two collection formats: some rows have plain
    integers, others have human strings like "7 коментарів", "70 поширень",
    "1,2 тис." (1200, Ukrainian thousand abbreviation with comma decimal),
    or the literal "NA". A plain int()/float() cast silently raised and
    got swallowed, writing None for every one of these instead of the
    real number."""
    value = (value or "").strip().replace("\xa0", " ")
    if not value or value.upper() == "NA":
        return None
    if re.match(r"^один\b", value, re.IGNORECASE):
        return 1

    m = re.match(r"^(\d+(?:[.,]\d+)?)\s*тис", value, re.IGNORECASE)
    if m:
        return round(float(m.group(1).replace(",", ".")) * 1_000)
    m = re.match(r"^(\d+(?:[.,]\d+)?)\s*млн", value, re.IGNORECASE)
    if m:
        return round(float(m.group(1).replace(",", ".")) * 1_000_000)

    m = re.match(r"^(\d+)", value)
    if m:
        return int(m.group(1))
    return None


def parse_post_date(value: str) -> datetime | None:
    value = (value or "").strip()
    if not value:
        return None
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError:
        return None


def corpus_within_window(
    corpus: list[tuple[str, str, str]],
    post_date: datetime | None,
    window_days: int = DATE_WINDOW_DAYS,
) -> list[tuple[str, str]]:
    """corpus entries are (page_id, date_str, text). Returns [(page_id, text)]
    restricted to +/-window_days of post_date. Falls back to the full
    corpus if the post has no parseable date."""
    if post_date is None:
        return [(pid, text) for pid, _date, text in corpus]

    lo = (post_date - timedelta(days=window_days)).date()
    hi = (post_date + timedelta(days=window_days)).date()
    out = []
    for pid, date_str, text in corpus:
        if not date_str:
            continue
        try:
            d = datetime.fromisoformat(date_str[:10]).date()
        except ValueError:
            continue
        if lo <= d <= hi:
            out.append((pid, text))
    return out


def upsert_prod_post_metrics(
    token: str,
    post_url: str,
    text: str,
    date_iso: str | None,
    likes: int | None,
    comments: int | None,
    shares: int | None,
    content_pulse_page_id: str | None,
    now_iso: str,
    index: dict[str, str],
) -> str:
    page_id = index.get(post_url)
    if page_id is None:
        page_id = nm.find_page_by_url(POST_METRICS_PROD_DB, token, post_url)

    props: dict = {"Metrics updated": {"date": {"start": now_iso}}}
    if likes is not None:
        props["Likes"] = {"number": likes}
    if comments is not None:
        props["Comments"] = {"number": comments}
    if shares is not None:
        props["Shares"] = {"number": shares}
    if content_pulse_page_id:
        props["Content Pulse item"] = {"relation": [{"id": content_pulse_page_id}]}

    if page_id:
        nm._request("PATCH", f"/pages/{page_id}", token, {"properties": props})
        index[post_url] = page_id
        return "updated"

    props.update({
        "Name": {"title": [{"text": {"content": (text or post_url)[:200]}}]},
        "Platform": {"select": {"name": "FB"}},
        "Post URL": {"url": post_url},
    })
    if date_iso:
        props["Post date"] = {"date": {"start": date_iso}}
    created = nm._request(
        "POST", "/pages", token,
        {"parent": {"database_id": POST_METRICS_PROD_DB}, "properties": props},
    )
    index[post_url] = created["id"]
    return "created"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", default="all_posts.csv")
    parser.add_argument("--limit", type=int, default=None, help="Only process the first N rows (testing).")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--progress-every", type=int, default=50)
    args = parser.parse_args()

    nm.load_env_file()
    import os
    token = os.environ["NOTION_TOKEN"]

    print("Building Content Pulse corpus (Channel contains FB) - cached across runs...")
    corpus = nc.build_corpus(
        token,
        CONTENT_PULSE_PROD_DB,
        str(CORPUS_CACHE_PATH),
        filter_body={"filter": {"property": "Channel", "multi_select": {"contains": "FB"}}},
    )
    print(f"Corpus: {len(corpus)} Content Pulse items (FB channel)")

    with open(args.input, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    if args.limit:
        rows = rows[: args.limit]
    print(f"Loaded {len(rows)} historical posts from {args.input}")

    index = nm.load_index(INDEX_PATH)
    now_iso = datetime.now(timezone.utc).isoformat()

    counts = {"created": 0, "updated": 0, "skipped": 0, "matched": 0}
    for i, row in enumerate(rows, start=1):
        url = (row.get("url") or "").strip()
        text = (row.get("text") or "").strip()
        if not url or not text:
            counts["skipped"] += 1
            continue

        post_date = parse_post_date(row.get("date", ""))
        window = corpus_within_window(corpus, post_date)
        matched_id = nc.find_matching_page(text, window)
        if matched_id:
            counts["matched"] += 1

        result = upsert_prod_post_metrics(
            token,
            post_url=url,
            text=text,
            date_iso=post_date.isoformat() if post_date else None,
            likes=to_int(row.get("likes", "")),
            comments=to_int(row.get("comments", "")),
            shares=to_int(row.get("shares", "")),
            content_pulse_page_id=matched_id,
            now_iso=now_iso,
            index=index,
        ) if not args.dry_run else ("dry-run")
        if not args.dry_run:
            counts[result] = counts.get(result, 0) + 1

        if i % args.progress_every == 0:
            nm.save_index(INDEX_PATH, index)
            print(f"[{i}/{len(rows)}] {counts}")

    if not args.dry_run:
        nm.save_index(INDEX_PATH, index)
    print("Final:", counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
