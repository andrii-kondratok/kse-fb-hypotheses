"""
Щоденний інкрементний скрап X (останні N днів) -> апсерт метрик у Notion Content Pulse.

Скрапить окремий CSV (не чіпає великий історичний twitter_mylovanov_posts.csv),
потім апсертить кожен рядок у Notion по Post URL, у поля X Likes / X Comments /
X Retweets / X Views / X metrics updated.

Запуск:
    python daily_twitter_to_notion.py --days 2 --cookies cookies_x.com.txt
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from datetime import date, timedelta
from pathlib import Path

import notion_metrics as nm

SCRAPER = Path(__file__).with_name("twitter_selenium_scraper.py")
OUTPUT_CSV = Path(__file__).with_name("daily_twitter_metrics.csv")


def run_scraper(days: int, cookies: str, headless: bool) -> None:
    start = (date.today() - timedelta(days=days - 1)).isoformat()
    end = date.today().isoformat()
    cmd = [
        sys.executable, str(SCRAPER),
        "--cookies", cookies,
        "--start", start,
        "--end", end,
        "--output", str(OUTPUT_CSV),
        "--overwrite",
    ]
    if headless:
        cmd.append("--headless")
    subprocess.run(cmd, check=True)


def load_rows() -> list[dict]:
    with OUTPUT_CSV.open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def to_int(value: str) -> int | None:
    value = (value or "").strip()
    return int(value) if value else None


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=2)
    parser.add_argument("--cookies", default="cookies_x.com.txt")
    parser.add_argument("--headless", action="store_true", default=True)
    parser.add_argument("--no-headless", dest="headless", action="store_false")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--skip-scrape", action="store_true", help="Reuse existing daily_twitter_metrics.csv")
    args = parser.parse_args()

    nm.load_env_file()
    import os
    token = os.environ["NOTION_TOKEN"]
    database_id = os.environ["NOTION_DATABASE_ID"]

    if not args.skip_scrape:
        run_scraper(args.days, args.cookies, args.headless)

    rows = load_rows()
    print(f"Loaded {len(rows)} rows from {OUTPUT_CSV}")

    now_iso = __import__("datetime").datetime.now(__import__("datetime").timezone.utc).isoformat()

    index_path = Path(__file__).with_name("notion_url_index.json")
    index = nm.load_index(index_path)

    counts = {"created": 0, "updated": 0, "dry-run-created": 0, "dry-run-updated": 0}
    for row in rows:
        metrics = nm.PostMetrics(
            platform="X",
            post_url=row["url"],
            text=row.get("text", ""),
            date_iso=row.get("created_at") or row.get("date", ""),
            likes=to_int(row.get("likes", "")),
            comments=to_int(row.get("comments", "")),
            shares=to_int(row.get("retweets", "")),
            views=to_int(row.get("impressions", "")),
        )
        result = nm.upsert_post_metrics(database_id, token, metrics, now_iso, dry_run=args.dry_run, index=index)
        counts[result] = counts.get(result, 0) + 1
        print(f"  {result:>18}  {metrics.post_url}")

    if not args.dry_run:
        nm.save_index(index_path, index)
    print("Summary:", counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
