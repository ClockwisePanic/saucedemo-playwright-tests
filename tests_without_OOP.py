import re
from playwright.sync_api import Page, expect

def test_login_wrong_password(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("standard_user")
    page.get_by_role("button", name = "Login").click()

    expect(page.get_by_text("Epic sadface: Username and password do not match any user in this service")).to_be_visible()
    expect(page).not_to_have_url(re.compile("inventory"))

def test_cart_icon_number(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name = "Login").click()
    product = page.locator(".inventory_item").filter(has_text = "Sauce Labs Backpack")
    product.get_by_role("button", name = "Add to cart").click()

    badge = page.locator(".shopping_cart_badge")
    expect(badge).to_have_text("1")

    product.get_by_role("button", name = "Remove").click()

    expect(badge).to_have_count(0)

def test_locked_out(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("locked_out_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name = "Login").click()

    expect(page.get_by_text("Epic sadface: Sorry, this user has been locked out.")).to_be_visible()
    expect(page).not_to_have_url(re.compile("inventory"))

def test_sort(page: Page):
    page.goto("https://www.saucedemo.com/")
    page.get_by_placeholder("Username").fill("standard_user")
    page.get_by_placeholder("Password").fill("secret_sauce")
    page.get_by_role("button", name = "Login").click()

    names = page.locator(".inventory_item_name")
    expect(names.first).to_be_visible() 
    alphabetically = names.all_text_contents()

    page.locator("[data-test='product-sort-container']").select_option("Name (Z to A)")

    expect(names).to_have_text(sorted(alphabetically, reverse = True))