import json
import platform
from pathlib import Path

import allure
import pytest
from playwright.sync_api import Error, expect

from config.settings import Settings
from pages.ajax_page import AjaxPage
from pages.sample_app_page import SampleAppPage
from pages.text_input_page import TextInputPage


@pytest.fixture(scope="session")
def settings():
    return Settings.from_env()


@pytest.fixture(scope="session")
def base_url(settings):
    return settings.base_url


@pytest.fixture(scope="session")
def browser_type_launch_args(browser_type_launch_args, settings):
    args = dict(browser_type_launch_args)
    if settings.browser_path:
        args["executable_path"] = settings.browser_path
    return args


@pytest.fixture(scope="session")
def browser_context_args(browser_context_args):
    return {**browser_context_args, "viewport": {"width": 1280, "height": 900}, "locale": "en-US"}


@pytest.fixture
def ui_page(page, settings, request):
    page.set_default_timeout(settings.action_timeout_ms)
    page.set_default_navigation_timeout(settings.navigation_timeout_ms)
    expect.set_options(timeout=settings.action_timeout_ms)
    request.node.ui_errors = []
    page.on("pageerror", lambda error: request.node.ui_errors.append(str(error)))
    page.on("console", lambda message: request.node.ui_errors.append(message.text)
            if message.type == "error" else None)
    return page


@pytest.fixture
def text_input(ui_page, settings):
    return TextInputPage(ui_page, settings).open()


@pytest.fixture
def ajax(ui_page, settings):
    return AjaxPage(ui_page, settings).open()


@pytest.fixture
def sample_app(ui_page, settings):
    return SampleAppPage(ui_page, settings).open()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    outcome = yield
    report = outcome.get_result()
    # Attach failures during page setup as well as results of completed tests.
    if report.when == "call" or (report.when == "setup" and report.failed):
        page = item.funcargs.get("ui_page")
        if page and not page.is_closed():
            try:
                allure.attach(page.screenshot(full_page=True), "Browser screenshot", allure.attachment_type.PNG)
                allure.attach(page.url, "Page URL", allure.attachment_type.TEXT)
                if report.failed:
                    allure.attach(page.content(), "Page HTML", allure.attachment_type.HTML)
            except Error as error:
                allure.attach(str(error), "Screenshot error", allure.attachment_type.TEXT)
        errors = getattr(item, "ui_errors", [])
        if errors:
            allure.attach(json.dumps(errors, ensure_ascii=False, indent=2),
                          "Browser errors", allure.attachment_type.JSON)


def pytest_sessionfinish(session, exitstatus):
    output = session.config.getoption("allure_report_dir")
    if output:
        path = Path(output)
        path.mkdir(parents=True, exist_ok=True)
        browsers = session.config.getoption("browser") or ["chromium"]
        (path / "environment.properties").write_text(
            f"Base.URL={Settings.from_env().base_url}\nPython={platform.python_version()}\n"
            f"Browser={','.join(browsers)}\n", encoding="utf-8",
        )
