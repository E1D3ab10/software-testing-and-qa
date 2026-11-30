from typing import Self

from playwright.sync_api import Page, expect


class BasePage:
    path: str
    heading: str

    def __init__(self, page: Page, base_url: str):
        self.page = page
        self.base_url = base_url

    def open(self) -> Self:
        response = self.page.goto(self.base_url + self.path, wait_until="domcontentloaded")
        if response is None or response.status != 200:
            status = response.status if response else "no response"
            raise RuntimeError(f"Page unavailable: {self.page.url}, HTTP {status}")
        expect(self.page.get_by_role("heading", name=self.heading, exact=True)).to_be_visible()
        return self
