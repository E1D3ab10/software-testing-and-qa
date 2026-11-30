from typing import Self

import allure
from playwright.sync_api import Page, expect

from config.settings import Settings


class BasePage:
    path: str
    heading: str

    def __init__(self, page: Page, settings: Settings):
        self.page = page
        self.settings = settings

    def open(self) -> Self:
        with allure.step(f"Открыть страницу {self.path}"):
            response = self.page.goto(
                self.settings.base_url + self.path, wait_until="domcontentloaded"
            )
            if response is None or response.status != 200:
                status = response.status if response else "no response"
                raise RuntimeError(f"Page unavailable: {self.page.url}, HTTP {status}")
            expect(self.page.get_by_role("heading", name=self.heading, exact=True)).to_be_visible()
        return self
