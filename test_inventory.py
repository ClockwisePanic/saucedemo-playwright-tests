import re
from playwright.sync_api import Page, expect
from login_page import LoginPage
from inventory_page import InventoryPage

def test_inventory_page(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    expect(inventory.header).to_be_visible()

def test_cart(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    inventory.add_to_cart("Sauce Labs Backpack")

    expect(inventory.cart_badge).to_have_text("1")
    inventory.open_cart()

    expect(logged_in_page).to_have_url(re.compile("cart"))

def test_sort_by(logged_in_page: Page):
    inventory = InventoryPage(logged_in_page)
    expect(inventory.names.first).to_be_visible() 
    alphabetically = inventory.names.all_text_contents()
    inventory.sort_by("Name (Z to A)")
    
    expect(inventory.names).to_have_text(sorted(alphabetically, reverse = True))
