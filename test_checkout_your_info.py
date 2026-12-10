import re
import pytest
from playwright.sync_api import Page, expect
from cart_page import CartPage
from checkout_your_info_page import CheckoutYourInfoPage
from checkout_overview_page import CheckoutOverviewPage

def test_checkout_go_to_overview(cart_with_two_products: Page)-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()

    checkout = CheckoutYourInfoPage(cart_with_two_products)
    checkout.fill_info("Name", "Surname", "123")
    checkout.continue_button.click()

    overview = CheckoutOverviewPage(cart_with_two_products)
    expect(overview.header).to_be_visible()

@pytest.mark.parametrize(
    "first_name, last_name, postal_code, expected_error",
    [
        ("", "Surname", "123", "Error: First Name is required"),
        ("Name", "", "123", "Error: Last Name is required"),
        ("Name", "Surname", "", "Error: Postal Code is required"),
    ],
    ids = ["no_first_name", "no_last_name", "no_postal_code"]
)

def test_required_fields(
    cart_with_two_products: Page,
    first_name: str,
    last_name: str,
    postal_code: str,
    expected_error: str
    )-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()

    checkout = CheckoutYourInfoPage(cart_with_two_products)
    checkout.fill_info(first_name, last_name, postal_code)
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text(expected_error)

def test_cancel_button(cart_with_two_products: Page)-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(cart_with_two_products)
    expect(checkout.header).to_be_visible()
    checkout.cancel_button.click()

    cart = CartPage(cart_with_two_products)
    expect(cart.header).to_be_visible()

