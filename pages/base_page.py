from playwright.sync_api import Page


class BasePage:
    """Base class shared by all page objects."""

    def __init__(self, page: Page) -> None:
        self.page = page

    def open(self, url: str) -> None:
        self.page.goto(url, wait_until="domcontentloaded")
