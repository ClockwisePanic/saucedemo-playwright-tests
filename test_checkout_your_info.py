import re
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

def test_wrong_first_name(cart_with_two_products: Page)-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(cart_with_two_products)
    checkout.fill_info("", "Surname", "123")
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text("Error: First Name is required")

def test_wrong_last_name(cart_with_two_products: Page)-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(cart_with_two_products)
    checkout.fill_info("Name", "", "123")
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text("Error: Last Name is required")

def test_wrong_postal_code(cart_with_two_products: Page)-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(cart_with_two_products)
    checkout.fill_info("Name", "Surname", "")
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text("Error: Postal Code is required")

def test_cancel_button(cart_with_two_products: Page)-> None:
    cart = CartPage(cart_with_two_products)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(cart_with_two_products)
    expect(checkout.header).to_be_visible()
    checkout.cancel_button.click()

    cart = CartPage(cart_with_two_products)
    expect(cart.header).to_be_visible()

