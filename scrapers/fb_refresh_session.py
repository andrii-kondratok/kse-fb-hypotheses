"""
Оновлення сесії Facebook для headless-скрапінгу.

Відкриває видиме вікно браузера. Залогінься вручну (включно з 2FA/капчею
якщо попросить), повернись у термінал і натисни Enter — сесія збережеться
у fb_state.json, який далі використовує headless-скрапер.

Запуск: python fb_refresh_session.py
"""

from playwright.sync_api import sync_playwright

STATE_FILE = "fb_state.json"


def main() -> None:
    with sync_playwright() as p:
        browser = p.chromium.launch(
            headless=False,
            args=["--disable-blink-features=AutomationControlled"],
        )
        ctx = browser.new_context(viewport={"width": 1280, "height": 900})
        page = ctx.new_page()
        page.goto("https://www.facebook.com/login", wait_until="domcontentloaded")

        input("\n>> Залогінься у вікні браузера, потім повернись сюди і натисни Enter: ")

        ctx.storage_state(path=STATE_FILE)
        print(f"Сесію збережено -> {STATE_FILE}")
        browser.close()


if __name__ == "__main__":
    main()
