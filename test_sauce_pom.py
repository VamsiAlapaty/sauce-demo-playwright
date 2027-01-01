"""Wamsi — Sauce Demo tests using Page Object Model.

Same tests that already pass (login, cart, checkout), but now the
locators live in pages/ classes and the tests read like English.
If the UI changes, fix one page class, not every test.

Run one test first:
    python -m pytest test_sauce_pom.py::test_login_success -v
Then all:
    python -m pytest test_sauce_pom.py -v
"""

import pytest
from playwright.sync_api import Page, expect

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@pytest.fixture(autouse=True)
def short_timeout(page: Page):
    # Fail in 5s, not 30s, if a locator is wrong.
    page.set_default_timeout(5000)


def login(page: Page) -> InventoryPage:
    login_page = LoginPage(page)
    login_page.open()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url("https://www.saucedemo.com/inventory.html")
    return InventoryPage(page)


def test_login_success(page: Page):
    login(page)
    expect(page.get_by_text("Products")).to_be_visible()


def test_add_backpack_to_cart(page: Page):
    inventory = login(page)
    inventory.add_to_cart("sauce-labs-backpack")
    expect(inventory.cart_badge).to_have_text("1")


def test_checkout_complete(page: Page):
    inventory = login(page)
    inventory.add_to_cart("sauce-labs-backpack")
    inventory.open_cart()
    CartPage(page).checkout()
    checkout = CheckoutPage(page)
    checkout.fill_details("Wamsi", "Alapaty", "98204")
    expect(page.get_by_text("Checkout: Overview")).to_be_visible()
    checkout.finish()
    expect(page.get_by_text("Thank you for your order!")).to_be_visible()
