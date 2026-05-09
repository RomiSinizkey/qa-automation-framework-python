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
