"""
ПРОТОТИП (тільки TEST-бази, продакшн Content Pulse не чіпає):

1. Скрапить X за останні --days днів (реальний headless скрап).
2. Тягне корпус текстів з Content Pulse - TEST (20 задубльованих постів).
3. Для кожного скрапнутого поста шукає відповідний Content Pulse - TEST item
   по підрядку тексту (не по URL - Content Pulse не має по одному URL на
   кожен під-пост дайджесту).
4. Апсертить у Post Metrics - TEST по Post URL (окремий локальний індекс),
   виставляючи Relation на знайдений Content Pulse item (або лишаючи
   порожнім, якщо збіг не знайдено - органічний пост).

Запуск:
    python test_match_and_upsert.py --days 2 --cookies cookies_x.com.txt
    python test_match_and_upsert.py --skip-scrape   # повторний прогін тим самим CSV
"""

from __future__ import annotations

import argparse
import csv
import subprocess
import sys
from datetime import date, datetime, timedelta, timezone
from pathlib import Path

import notion_metrics as nm
import notion_content as nc

SCRAPER = Path(__file__).with_name("twitter_selenium_scraper.py")
OUTPUT_CSV = Path(__file__).with_name("test_twitter_metrics.csv")
INDEX_PATH = Path(__file__).with_name("notion_url_index_test.json")

CONTENT_PULSE_TEST_DB = "f2a70bf74d804d588eeaf73b7fe6d440"
POST_METRICS_TEST_DB = "37c20575683f4472a7efcfd7c4390ffe"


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


def build_content_pulse_corpus(token: str) -> list[tuple[str, str, str]]:
    """Returns list of (page_id, page_url, normalized_full_text)."""
    result = nm._request(
        "POST", f"/databases/{CONTENT_PULSE_TEST_DB}/query", token, {"page_size": 100}
    )
    corpus = []
    for page in result.get("results", []):
        page_id = page["id"]
        props = page.get("properties", {})
        body_prop = props.get("body_for_data_analysis", {})
        body_text = "".join(t.get("plain_text", "") for t in body_prop.get("rich_text", []))
        full_text = nc.get_page_full_text(token, page_id, body_text)
        corpus.append((page_id, page["url"], nc.normalize(full_text)))
    return corpus


def upsert_post_metrics_test(
    token: str,
    post_url: str,
    text: str,
    date_iso: str,
    likes: int | None,
    comments: int | None,
    shares: int | None,
    views: int | None,
    content_pulse_page_id: str | None,
    now_iso: str,
    index: dict[str, str],
) -> str:
    page_id = index.get(post_url)
    if page_id is None:
        found = nm.find_page_by_url(POST_METRICS_TEST_DB, token, post_url)
        page_id = found

    props: dict = {
        "Metrics updated": {"date": {"start": now_iso}},
    }
    if likes is not None:
        props["Likes"] = {"number": likes}
    if comments is not None:
        props["Comments"] = {"number": comments}
    if shares is not None:
        props["Shares"] = {"number": shares}
    if views is not None:
        props["Views"] = {"number": views}
    if content_pulse_page_id:
        props["Content Pulse item"] = {"relation": [{"id": content_pulse_page_id}]}

    if page_id:
        nm._request("PATCH", f"/pages/{page_id}", token, {"properties": props})
        index[post_url] = page_id
        return "updated"

    props.update({
        "Name": {"title": [{"text": {"content": text[:200] or post_url}}]},
        "Platform": {"select": {"name": "X"}},
        "Post URL": {"url": post_url},
        "Post date": {"date": {"start": date_iso}},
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
    parser.add_argument("--cookies", default="cookies_x.com.txt")
    parser.add_argument("--headless", action="store_true", default=True)
    parser.add_argument("--no-headless", dest="headless", action="store_false")
    parser.add_argument("--skip-scrape", action="store_true")
    args = parser.parse_args()

    nm.load_env_file()
    import os
    token = os.environ["NOTION_TOKEN"]

    if not args.skip_scrape:
        run_scraper(args.days, args.cookies, args.headless)

    rows = load_rows()
    print(f"Loaded {len(rows)} scraped posts from {OUTPUT_CSV}")

    print("Building Content Pulse - TEST corpus...")
    corpus = build_content_pulse_corpus(token)
    corpus_lookup = [(pid, text) for pid, _url, text in corpus]
    title_by_id = {pid: url for pid, url, _text in corpus}
    print(f"Corpus: {len(corpus)} Content Pulse - TEST items")

    index = nm.load_index(INDEX_PATH)
    now_iso = datetime.now(timezone.utc).isoformat()

    counts = {"created": 0, "updated": 0}
    for row in rows:
        matched_id = nc.find_matching_page(row.get("text", ""), corpus_lookup)
        result = upsert_post_metrics_test(
            token,
            post_url=row["url"],
            text=row.get("text", ""),
            date_iso=row.get("created_at") or row.get("date", ""),
            likes=to_int(row.get("likes", "")),
            comments=to_int(row.get("comments", "")),
            shares=to_int(row.get("retweets", "")),
            views=to_int(row.get("impressions", "")),
            content_pulse_page_id=matched_id,
            now_iso=now_iso,
            index=index,
        )
        counts[result] = counts.get(result, 0) + 1
        match_label = title_by_id.get(matched_id, "no match") if matched_id else "no match"
        print(f"  {result:>8}  {row['url']}  <- {match_label}")

    nm.save_index(INDEX_PATH, index)
    print("Summary:", counts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
