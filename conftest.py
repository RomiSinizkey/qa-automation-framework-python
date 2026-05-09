import os

import pytest
from playwright.sync_api import sync_playwright

from utils.api_client import ReqresClient
from utils.config import Config


@pytest.fixture(scope="session")
def config() -> Config:
    """Central configuration object used by both API and UI tests."""
    return Config()


@pytest.fixture(scope="session")
def reqres_client(config: Config) -> ReqresClient:
    """Reusable API client so tests do not repeat base URLs and headers."""
    return ReqresClient(base_url=config.reqres_base_url, api_key=config.reqres_api_key)


@pytest.fixture(scope="session")
def browser():
    """Start one browser for the test session to keep UI tests fast."""
    headless = os.getenv("HEADLESS", "true").lower() == "true"

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch(headless=headless)
        yield browser
        browser.close()


@pytest.fixture()
def page(browser):
    """Create a fresh browser context and page for each UI test."""
    context = browser.new_context()
    page = context.new_page()
    yield page
    context.close()


# Take screenshot on UI test failure
import datetime
@pytest.hookimpl(tryfirst=True, hookwrapper=True)
def pytest_runtest_makereport(item, call):
    # Execute all other hooks to obtain the report object
    outcome = yield
    rep = outcome.get_result()
    # Only take screenshot for UI tests on failure
    if rep.when == "call" and rep.failed and "page" in item.fixturenames:
        page = item.funcargs.get("page")
        screenshots_dir = os.path.join(os.path.dirname(__file__), "screenshots")
        os.makedirs(screenshots_dir, exist_ok=True)
        # Use test name and timestamp for filename
        timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"{item.name}_{timestamp}.png"
        filepath = os.path.join(screenshots_dir, filename)
        try:
            page.screenshot(path=filepath, full_page=True)
            rep.extra = getattr(rep, "extra", [])
            rep.extra.append({"name": "screenshot", "path": filepath})
        except Exception:
            pass  # Don't let screenshot errors break the test run
