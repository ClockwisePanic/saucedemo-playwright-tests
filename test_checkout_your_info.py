import re
from playwright.sync_api import Page, expect
from inventory_page import InventoryPage
from cart_page import CartPage
from checkout_your_info_page import CheckoutYourInfoPage
from checkout_overview_page import CheckoutOverviewPage

def test_checkout_go_to_overview(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()
    
    cart = CartPage(logged_in_page)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()

    checkout = CheckoutYourInfoPage(logged_in_page)
    checkout.fill_info("Name", "Surname", "123")
    checkout.continue_button.click()

    overview = CheckoutOverviewPage(logged_in_page)
    expect(overview.header).to_be_visible()

def test_wrong_first_name(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()
        
    cart = CartPage(logged_in_page)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(logged_in_page)
    checkout.fill_info("", "Surname", "123")
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text("Error: First Name is required")

def test_wrong_last_name(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()
        
    cart = CartPage(logged_in_page)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(logged_in_page)
    checkout.fill_info("Name", "", "123")
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text("Error: Last Name is required")

def test_wrong_postal_code(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()
        
    cart = CartPage(logged_in_page)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(logged_in_page)
    checkout.fill_info("Name", "Surname", "")
    checkout.continue_button.click()

    expect(checkout.error_message).to_contain_text("Error: Postal Code is required")

def test_cancel_button(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()
        
    cart = CartPage(logged_in_page)
    expect(cart.items).to_have_count(2)
    cart.checkout_button.click()
    
    checkout = CheckoutYourInfoPage(logged_in_page)
    expect(checkout.header).to_be_visible()
    checkout.cancel_button.click()

    cart = CartPage(logged_in_page)
    expect(cart.header).to_be_visible()

