from playwright.sync_api import Page, expect
from inventory_page import InventoryPage
from cart_page import CartPage

def test_cart(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.cart_button.click()

    cart = CartPage(logged_in_page)
    expect(cart.header).to_be_visible()

def test_added_product_in_cart(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()

    cart = CartPage(logged_in_page)
    expect(cart.items).to_have_count(2)
    expect(cart.item("Sauce Labs Backpack")).to_be_visible()
    expect(cart.item("Sauce Labs Onesie")).to_be_visible()

def test_cart_counter(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.add_to_cart("Sauce Labs Onesie")
    inventory.cart_button.click()

    cart = CartPage(logged_in_page)
    expect(cart.cart_badge).to_have_text("2")

def test_remove_product(logged_in_page: Page)-> None:
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.cart_button.click()

    cart = CartPage(logged_in_page)
    cart.remove("Sauce Labs Backpack")

    expect(cart.item("Sauce Labs Backpack")).not_to_be_visible()
    expect(cart.cart_badge).to_have_count(0)

    
