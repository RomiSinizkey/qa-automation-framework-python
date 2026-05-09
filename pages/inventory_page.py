import re

from playwright.sync_api import expect

from pages.base_page import BasePage


class InventoryPage(BasePage):
    """Page Object Model class for the SauceDemo inventory page."""

    PAGE_TITLE = ".title"
    CART_BADGE = ".shopping_cart_badge"
    BACKPACK_ADD_BUTTON = "#add-to-cart-sauce-labs-backpack"
    BACKPACK_REMOVE_BUTTON = "#remove-sauce-labs-backpack"
    MENU_BUTTON = "#react-burger-menu-btn"
    LOGOUT_LINK = "#logout_sidebar_link"

    def assert_loaded(self) -> None:
        expect(self.page).to_have_url(re.compile(r".*/inventory\.html"))
        expect(self.page.locator(self.PAGE_TITLE)).to_have_text("Products")

    def add_backpack_to_cart(self) -> None:
        self.page.click(self.BACKPACK_ADD_BUTTON)

    def remove_backpack_from_cart(self) -> None:
        self.page.click(self.BACKPACK_REMOVE_BUTTON)

    def assert_cart_count(self, expected_count: int) -> None:
        expect(self.page.locator(self.CART_BADGE)).to_have_text(str(expected_count))

    def logout(self) -> None:
        # Open the menu and click logout
        self.page.click(self.MENU_BUTTON)
        self.page.wait_for_selector(self.LOGOUT_LINK)
        self.page.click(self.LOGOUT_LINK)
