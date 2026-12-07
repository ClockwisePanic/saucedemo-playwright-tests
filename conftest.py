import re
import pytest
from playwright.sync_api import Page, expect
from login_page import LoginPage
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_your_info_page import CheckoutYourInfoPage

@pytest.fixture
def logged_in_page(page: Page) -> Page:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile("inventory"))
    return page

@pytest.fixture
def cart_with_two_products(logged_in_page: Page)-> Page:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.open_cart()
    return logged_in_page

@pytest.fixture
def checkout_info_filled(cart_with_two_products: Page)-> Page:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()   
    checkout = CheckoutYourInfoPage(cart_with_two_products)
    checkout.fill_info("Name", "Surname", "123")
    checkout.continue_button.click()
    return cart_with_two_products
