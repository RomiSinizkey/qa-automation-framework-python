from playwright.sync_api import expect

from pages.base_page import BasePage


class LoginPage(BasePage):
    """Page Object Model class for the SauceDemo login page."""

    USERNAME_INPUT = "#user-name"
    PASSWORD_INPUT = "#password"
    LOGIN_BUTTON = "#login-button"
    ERROR_MESSAGE = "[data-test='error']"

    def assert_login_button_visible(self) -> None:
        # Used to verify logout returns to login page
        expect(self.page.locator(self.LOGIN_BUTTON)).to_be_visible()

    def login(self, username: str, password: str) -> None:
        # A single business action hides low-level selectors from the test.
        self.page.fill(self.USERNAME_INPUT, username)
        self.page.fill(self.PASSWORD_INPUT, password)
        self.page.click(self.LOGIN_BUTTON)

    def assert_error_is_visible(self) -> None:
        expect(self.page.locator(self.ERROR_MESSAGE)).to_be_visible()
