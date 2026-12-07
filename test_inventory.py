import re
from playwright.sync_api import Page, expect
from login_page import LoginPage
from inventory_page import InventoryPage

def test_inventory_page(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")
    
    inventory = InventoryPage(page)
    expect(inventory.header).to_be_visible()

def test_cart(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")
        
    inventory = InventoryPage(page)
    expect(inventory.header).to_be_visible()
    inventory.add_to_cart("Sauce Labs Backpack")
    inventory.open_cart()

    expect(page).to_have_url(re.compile("cart"))
