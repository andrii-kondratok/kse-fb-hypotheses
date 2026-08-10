"""
Додає Category (content_type з гіпотез-класифікації) в існуючі рядки
production Post Metrics, приєднуючи по Post URL до data/classified_posts_V3.csv.

Не чіпає рядки без збігу (органічні/некласифіковані пости лишаються без
Category - це нормально, класифікація покриває ~98% FB-історії).

Запуск:
    python backfill_category_fb.py
    python backfill_category_fb.py --dry-run --limit 20
"""

from __future__ import annotations

import argparse
import csv

import notion_metrics as nm

POST_METRICS_PROD_DB = "570dde03224a4f178fd3bbab048e8ca0"


def load_category_map(path: str) -> dict[str, str]:
    with open(path, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.DictReader(f))
    return {r["url"]: r["content_type"] for r in rows if r.get("url") and r.get("content_type")}


def iter_post_metrics_pages(token: str, platform: str | None = None):
    body: dict = {"page_size": 100}
    if platform:
        body["filter"] = {"property": "Platform", "select": {"equals": platform}}
    cursor = None
    while True:
        if cursor:
            body["start_cursor"] = cursor
        result = nm._request("POST", f"/databases/{POST_METRICS_PROD_DB}/query", token, body)
        for page in result.get("results", []):
            yield page
        if result.get("has_more"):
            cursor = result["next_cursor"]
        else:
            break


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--csv", default="data/classified_posts_V3.csv")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--limit", type=int, default=None)
    parser.add_argument("--progress-every", type=int, default=100)
    args = parser.parse_args()

    nm.load_env_file()
    import os
    token = os.environ["NOTION_TOKEN"]

    category_map = load_category_map(args.csv)
    print(f"Loaded {len(category_map)} classified URLs from {args.csv}")

    counts = {"set": 0, "already_set": 0, "no_match": 0}
    processed = 0
    for page in iter_post_metrics_pages(token, platform="FB"):
        if args.limit and processed >= args.limit:
            break
        processed += 1

        page_id = page["id"]
        props = page.get("properties", {})
        post_url = (props.get("Post URL") or {}).get("url") or ""
        current_category = ((props.get("Category") or {}).get("select") or {}).get("name")

        category = category_map.get(post_url)
        if not category:
            counts["no_match"] += 1
            continue
        if current_category == category:
            counts["already_set"] += 1
            continue

        if not args.dry_run:
            nm._request("PATCH", f"/pages/{page_id}", token, {
                "properties": {"Category": {"select": {"name": category}}}
            })
        counts["set"] += 1

        if processed % args.progress_every == 0:
            print(f"[{processed}] {counts}")

    print("Final:", counts, "| total processed:", processed)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
