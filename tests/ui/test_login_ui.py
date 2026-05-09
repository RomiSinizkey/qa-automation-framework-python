import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
def test_valid_login(page, config):
    """Verify that a valid SauceDemo user can log in successfully."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(config.saucedemo_base_url)
    login_page.login(config.saucedemo_username, config.saucedemo_password)

    inventory_page.assert_loaded()


@pytest.mark.ui
def test_invalid_login(page, config):
    """Verify that SauceDemo displays an error for invalid credentials."""
    login_page = LoginPage(page)

    login_page.open(config.saucedemo_base_url)
    login_page.login("wrong_user", "wrong_password")

    login_page.assert_error_is_visible()
