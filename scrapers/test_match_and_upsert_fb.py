"""
Той самий підхід, що й test_match_and_upsert.py (X), але для Facebook:
скрап (fb_incremental_scraper.py) -> fuzzy text-matching проти Content
Pulse - TEST -> апсерт у Post Metrics - TEST (Platform=FB, без Views -
FB не показує перегляди постів).

Запуск:
    python test_match_and_upsert_fb.py --days 2
    python test_match_and_upsert_fb.py --skip-scrape
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import notion_metrics as nm
import notion_content as nc
import test_match_and_upsert as tmu  # reuse build_content_pulse_corpus

SCRAPER = Path(__file__).with_name("fb_incremental_scraper.py")
OUTPUT_CSV = Path(__file__).with_name("test_fb_metrics.csv")
INDEX_PATH = Path(__file__).with_name("notion_url_index_test_fb.json")

POST_METRICS_TEST_DB = tmu.POST_METRICS_TEST_DB


def run_scraper(days: int, state_file: str) -> None:
    cmd = [
        sys.executable, str(SCRAPER),
        "--days", str(days),
        "--state", state_file,
        "--output", str(OUTPUT_CSV),
    ]
    subprocess.run(cmd, check=True)


def load_rows() -> list[dict]:
    with OUTPUT_CSV.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def to_int(value: str) -> int | None:
    value = (value or "").strip()
    return int(value) if value else None


def upsert_post_metrics_test_fb(
    token: str,
    post_url: str,
    text: str,
    date_iso: str,
    likes: int | None,
    comments: int | None,
    shares: int | None,
    content_pulse_page_id: str | None,
    now_iso: str,
    index: dict[str, str],
) -> str:
    page_id = index.get(post_url)
    if page_id is None:
        page_id = nm.find_page_by_url(POST_METRICS_TEST_DB, token, post_url)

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
        "Name": {"title": [{"text": {"content": text[:200] or post_url}}]},
        "Platform": {"select": {"name": "FB"}},
        "Post URL": {"url": post_url},
        "Post date": {"date": {"start": date_iso}} if date_iso else {"date": None},
    })
    created = nm._request(
        "POST", "/pages", token,
        {"parent": {"database_id": POST_METRICS_TEST_DB}, "properties": props},
    )
    index[post_url] = created["id"]
    return "created"


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=2)
    parser.add_argument("--state", default="fb_state.json")
    parser.add_argument("--skip-scrape", action="store_true")
    parser.add_argument("--dry-run", action="store_true")
    args = parser.parse_args()

    nm.load_env_file()
    import os
    token = os.environ["NOTION_TOKEN"]

    if not args.skip_scrape:
        run_scraper(args.days, args.state)

    rows = load_rows()
    print(f"Loaded {len(rows)} scraped FB posts from {OUTPUT_CSV}")

    print("Building Content Pulse - TEST corpus...")
    corpus = tmu.build_content_pulse_corpus(token)
    corpus_lookup = [(pid, text) for pid, _url, text in corpus]
    title_by_id = {pid: url for pid, url, _ in corpus}
    print(f"Corpus: {len(corpus)} Content Pulse - TEST items")

    index = nm.load_index(INDEX_PATH)
    now_iso = datetime.now(timezone.utc).isoformat()

    counts = {"created": 0, "updated": 0}
    for row in rows:
        matched_id = nc.find_matching_page(row.get("text", ""), corpus_lookup)
        result = upsert_post_metrics_test_fb(
            token,
            post_url=row["url"],
            text=row.get("text", ""),
            date_iso=row.get("date_iso") or "",
            likes=to_int(row.get("likes", "")),
            comments=to_int(row.get("comments", "")),
            shares=to_int(row.get("shares", "")),
            content_pulse_page_id=matched_id,
            now_iso=now_iso,
            index=index,
        )
        counts[result] = counts.get(result, 0) + 1
        match_label = title_by_id.get(matched_id, "no match") if matched_id else "no match"
        print(f"  {result:>8}  {row['url']}  <- {match_label}")

    if not args.dry_run:
        nm.save_index(INDEX_PATH, index)
    print("Summary:", counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
