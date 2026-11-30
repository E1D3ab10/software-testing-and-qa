"""Capture the generated Allure report through a temporary local HTTP server."""
import os
import threading
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from playwright.sync_api import sync_playwright

ROOT = Path(__file__).resolve().parents[1]


class ReportHandler(SimpleHTTPRequestHandler):
    def log_message(self, format, *args):
        pass


def main():
    server = ThreadingHTTPServer(
        ("127.0.0.1", 0), partial(ReportHandler, directory=str(ROOT / "allure-report"))
    )
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    try:
        with sync_playwright() as playwright:
            browser_path = os.getenv("BROWSER_PATH")
            args = {"executable_path": browser_path} if browser_path else {}
            browser = playwright.chromium.launch(**args)
            try:
                page = browser.new_page(viewport={"width": 1440, "height": 1100})
                page.goto(f"http://127.0.0.1:{server.server_port}/", wait_until="networkidle")
                page.locator(".summary-widget__stats").wait_for()
                page.evaluate("document.fonts.ready")
                (ROOT / "docs").mkdir(exist_ok=True)
                page.screenshot(path=str(ROOT / "docs/allure-overview.png"), full_page=True)
                print("Saved docs/allure-overview.png")
            finally:
                browser.close()
    finally:
        server.shutdown()
        server.server_close()
        thread.join()


if __name__ == "__main__":
    main()
