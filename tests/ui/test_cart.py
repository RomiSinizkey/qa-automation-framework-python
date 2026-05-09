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
