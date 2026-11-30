import os

import pytest
from playwright.sync_api import expect

from pages.ajax_page import AjaxPage
from pages.sample_app_page import SampleAppPage
from pages.text_input_page import TextInputPage

BASE_URL = os.getenv("BASE_URL", "http://www.uitestingplayground.com").rstrip("/")


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1280, "height": 900}, "locale": "en-US"}


@pytest.fixture
def ui_page(page):
    page.set_default_timeout(10_000)
    page.set_default_navigation_timeout(30_000)
    expect.set_options(timeout=10_000)
    return page


@pytest.fixture
def text_input(ui_page):
    return TextInputPage(ui_page, BASE_URL).open()


@pytest.fixture
def ajax(ui_page):
    return AjaxPage(ui_page, BASE_URL).open()


@pytest.fixture
def sample_app(ui_page):
    return SampleAppPage(ui_page, BASE_URL).open()
