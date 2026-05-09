import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.mark.ui
def test_add_item_to_cart(page, config):
    """Verify that a logged-in user can add an item to the cart."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(config.saucedemo_base_url)
    login_page.login(config.saucedemo_username, config.saucedemo_password)
    inventory_page.assert_loaded()

    inventory_page.add_backpack_to_cart()

    inventory_page.assert_cart_count(1)


@pytest.mark.ui
def test_remove_item_from_cart(page, config):
    """Verify that a user can remove an item from the cart."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(config.saucedemo_base_url)
    login_page.login(config.saucedemo_username, config.saucedemo_password)
    inventory_page.assert_loaded()
    inventory_page.add_backpack_to_cart()
    inventory_page.assert_cart_count(1)
    inventory_page.remove_backpack_from_cart()
    inventory_page.assert_cart_count(0)


@pytest.mark.ui
def test_cart_badge_shows_correct_count(page, config):
    """Verify that the cart badge updates when items are added/removed."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(config.saucedemo_base_url)
    login_page.login(config.saucedemo_username, config.saucedemo_password)
    inventory_page.assert_loaded()
    inventory_page.add_backpack_to_cart()
    inventory_page.assert_cart_count(1)
    inventory_page.remove_backpack_from_cart()
    inventory_page.assert_cart_count(0)


@pytest.mark.ui
def test_logout_flow(page, config):
    """Verify that a user can log out successfully."""
    login_page = LoginPage(page)
    inventory_page = InventoryPage(page)

    login_page.open(config.saucedemo_base_url)
    login_page.login(config.saucedemo_username, config.saucedemo_password)
    inventory_page.assert_loaded()
    inventory_page.logout()
    login_page.assert_login_button_visible()
