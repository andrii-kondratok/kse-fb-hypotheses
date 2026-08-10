"""
Інкрементний headless-скрапер Facebook (останні N днів) через збережену
сесію fb_state.json (Playwright storage_state, без пароля в коді).

DOM-парсинг (не CSS-класи FB, які нестабільні - атомарні класи змінюються):
  - Один page.evaluate на кожен [role="article"], що відсікає вкладені
    коментарі за DOM-порядком (усе після плейсхолдера "Напишіть коментар…"
    ігнорується).
  - Пост відрізняється від коментаря по permalink: у коментаря завжди є
    "comment_id=" в URL, у поста - ніколи.
  - Лайки/коменти/поширення - це перші три "голі числа" в role="button"
    елементах у порядку [реакції, коментарі, поширення] (стандартний
    footer-бар FB). Сума по типах реакцій (aria-label "Подобається: N
    людей") ненадійна - FB не завжди показує всі типи в aria-label,
    тому видиме число з футер-бару точніше.
  - Дата - лише ВІДНОСНА ("N хв"/"N год"/"N дн." або абсолютна для старих
    постів) - FB прибрав title-атрибут з точним часом. Для "N дн."
    приймаємо похибку в межах доби - для щоденного скрапу з перезаписом
    останніх 2 днів це не критично.

Запуск:
    python fb_incremental_scraper.py --days 2 --state fb_state.json --output daily_fb_metrics.csv
"""

from __future__ import annotations

import argparse
import csv
import json
import re
from dataclasses import dataclass, asdict
from datetime import datetime, timedelta, timezone
from pathlib import Path

from playwright.sync_api import sync_playwright

PROFILE_ID = "100004775745586"
PROFILE_URL = f"https://www.facebook.com/profile.php?id={PROFILE_ID}&sk=timeline"

MONTHS_UK = {
    "січня": 1, "лютого": 2, "березня": 3, "квітня": 4, "травня": 5, "червня": 6,
    "липня": 7, "серпня": 8, "вересня": 9, "жовтня": 10, "листопада": 11, "грудня": 12,
}

CSV_FIELDS = ["fb_post_id", "url", "date_label", "date_iso", "text", "likes", "comments", "shares"]

JS_EXTRACT = r"""
(article) => {
  const allEls = Array.from(article.querySelectorAll("*"));
  const composerIdx = allEls.findIndex(el => (el.getAttribute("aria-label")||"").includes("Напишіть коментар"));
  const cutoff = composerIdx === -1 ? allEls.length : composerIdx;
  const preEls = allEls.slice(0, cutoff);

  const seenText = new Set();
  const texts = [];
  for (const el of preEls) {
    if (el.getAttribute("dir") === "auto") {
      const t = (el.innerText || "").trim();
      if (t && !seenText.has(t)) { seenText.add(t); texts.push(t); }
    }
  }

  const MONTHS_RE = /\d{1,2}\s+(січня|лютого|березня|квітня|травня|червня|липня|серпня|вересня|жовтня|листопада|грудня)/i;
  let dateLabel = null, permalink = null;
  for (const el of preEls) {
    if (el.tagName === "A" && el.getAttribute("aria-label")) {
      const label = el.getAttribute("aria-label");
      if (/^\d+\s*(хв|год|дн|тиж|міс)/.test(label) || /^(вчора|сьогодні)/i.test(label) || MONTHS_RE.test(label)) {
        dateLabel = label;
        permalink = el.href;
      }
    }
  }
  if (!permalink) {
    for (const el of preEls) {
      if (el.tagName === "A" && el.href && /story_fbid|permalink|\/posts\/|story\.php/.test(el.href)) {
        permalink = el.href;
        break;
      }
    }
  }

  const bareNumbers = [];
  for (const el of preEls) {
    if (el.getAttribute("role") === "button") {
      const t = (el.innerText||"").trim();
      if (/^[\d.,]+$/.test(t)) bareNumbers.push(parseInt(t.replace(/[^\d]/g,""),10));
    }
  }

  return {texts, dateLabel, permalink, bareNumbers};
}
"""


@dataclass
class FbPost:
    fb_post_id: str
    url: str
    date_label: str | None
    date_iso: str | None
    text: str
    likes: int | None
    comments: int | None
    shares: int | None


def clean_post_text(texts: list[str]) -> str:
    if not texts:
        return ""
    main = texts[0]
    for other in texts[1:]:
        suffix = "\n" + other
        if main.endswith(suffix):
            main = main[: -len(suffix)]
            break
    return main.strip()


def canonical_url_and_id(raw_url: str | None) -> tuple[str, str] | None:
    if not raw_url:
        return None
    clean = raw_url.split("&__cft__")[0].split("?__cft__")[0]
    m = re.search(r"story_fbid=(pfbid[\w-]+|\d+)", clean)
    if m:
        post_id = m.group(1)
        base = clean.split("story_fbid=")[0] + f"story_fbid={post_id}"
        m2 = re.search(r"[?&]id=(\d+)", clean)
        if m2:
            base += f"&id={m2.group(1)}"
        return base, post_id
    m = re.search(r"/(?:posts|videos|reel)/([\w-]+)", clean)
    if m:
        return clean.split("?")[0], m.group(1)
    return clean.split("?")[0], clean


def parse_relative_date(label: str | None, now: datetime) -> datetime | None:
    if not label:
        return None
    label = label.strip()

    m = re.match(r"^(\d+)\s*хв", label)
    if m:
        return now - timedelta(minutes=int(m.group(1)))
    m = re.match(r"^(\d+)\s*год", label)
    if m:
        return now - timedelta(hours=int(m.group(1)))
    m = re.match(r"^(\d+)\s*дн", label)
    if m:
        return now - timedelta(days=int(m.group(1)))
    m = re.match(r"^(\d+)\s*тиж", label)
    if m:
        return now - timedelta(weeks=int(m.group(1)))
    if re.match(r"^вчора", label, re.IGNORECASE):
        return now - timedelta(days=1)
    if re.match(r"^сьогодні", label, re.IGNORECASE):
        return now

    m = re.search(r"(\d{1,2})\s+([а-яїєі]+)\s*(\d{4})?", label.lower())
    if m:
        day = int(m.group(1))
        month = MONTHS_UK.get(m.group(2))
        if month:
            year = int(m.group(3)) if m.group(3) else now.year
            time_m = re.search(r"о\s+(\d{1,2}):(\d{2})", label.lower())
            hour, minute = (int(time_m.group(1)), int(time_m.group(2))) if time_m else (12, 0)
            try:
                return datetime(year, month, day, hour, minute, tzinfo=now.tzinfo)
            except ValueError:
                return None
    return None


def is_real_post(record: dict) -> bool:
    permalink = record.get("permalink")
    if not permalink or "comment_id=" in permalink:
        return False
    if len(record.get("bareNumbers") or []) < 1:
        return False
    text = clean_post_text(record.get("texts") or [])
    return len(text) >= 10


def scrape(
    state_file: str,
    days: int,
    max_stale_scrolls: int = 15,
    progress_every: int = 20,
    checkpoint_path: str | None = None,
    max_scrolls: int = 3000,
) -> list[FbPost]:
    now = datetime.now(timezone.utc)
    cutoff = now - timedelta(days=days)

    posts: dict[str, FbPost] = {}
    stale = 0

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=["--disable-blink-features=AutomationControlled"])
        ctx = browser.new_context(storage_state=state_file, viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.goto(PROFILE_URL, wait_until="domcontentloaded", timeout=30000)
        page.wait_for_timeout(5000)
        page.mouse.click(640, 400)

        def collect() -> int:
            nonlocal stale
            new_count = 0
            too_old_streak = 0
            for article in page.query_selector_all('[role="article"]'):
                try:
                    record = article.evaluate(JS_EXTRACT)
                except Exception:
                    continue
                if not is_real_post(record):
                    continue

                canon = canonical_url_and_id(record.get("permalink"))
                if not canon:
                    continue
                url, post_id = canon

                dt = parse_relative_date(record.get("dateLabel"), now)
                if dt is not None and dt < cutoff:
                    too_old_streak += 1
                    continue
                too_old_streak = 0

                if post_id in posts:
                    continue

                bare = record.get("bareNumbers") or []
                posts[post_id] = FbPost(
                    fb_post_id=post_id,
                    url=url,
                    date_label=record.get("dateLabel"),
                    date_iso=dt.isoformat() if dt else None,
                    text=clean_post_text(record.get("texts") or []),
                    likes=bare[0] if len(bare) > 0 else None,
                    comments=bare[1] if len(bare) > 1 else None,
                    shares=bare[2] if len(bare) > 2 else None,
                )
                new_count += 1
            return new_count

        collect()
        scroll_count = 0
        while stale < max_stale_scrolls and scroll_count < max_scrolls:
            page.mouse.wheel(0, 900)
            page.wait_for_timeout(500)
            added = collect()
            scroll_count += 1
            if added > 0:
                stale = 0
            else:
                stale += 1
            if scroll_count % progress_every == 0:
                oldest = min((p.date_iso for p in posts.values() if p.date_iso), default=None)
                print(f"  ...scroll {scroll_count}, {len(posts)} posts collected so far, oldest={oldest}, stale={stale}/{max_stale_scrolls}")
                if checkpoint_path:
                    write_csv(list(posts.values()), checkpoint_path)

        browser.close()

    return list(posts.values())


def write_csv(posts: list[FbPost], path: str) -> None:
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=CSV_FIELDS)
        writer.writeheader()
        for post in posts:
            writer.writerow(asdict(post))


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--days", type=int, default=2)
    parser.add_argument("--state", default="fb_state.json")
    parser.add_argument("--output", default="daily_fb_metrics.csv")
    parser.add_argument("--max-stale-scrolls", type=int, default=15,
                         help="Consecutive no-new-post scrolls before stopping. Raise for long catch-up ranges.")
    args = parser.parse_args()

    posts = scrape(args.state, args.days, max_stale_scrolls=args.max_stale_scrolls, checkpoint_path=args.output)
    write_csv(posts, args.output)
    print(f"Scraped {len(posts)} FB posts (last {args.days} days) -> {args.output}")
    for post in sorted(posts, key=lambda p: p.date_iso or "", reverse=True):
        print(f"  {post.date_label:>8}  likes={post.likes} comments={post.comments} shares={post.shares}  {post.text[:60]!r}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
