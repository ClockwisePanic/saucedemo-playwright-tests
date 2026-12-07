import re
from playwright.sync_api import Page, expect


def test_title(page: Page):
    page.goto("https://www.saucedemo.com")
    expect(page).to_have_title("Swag Labs")

def test_login(page: Page):
    page.goto("https://www.saucedemo.com")
    username = page.get_by_placeholder("Username")
    password = page.get_by_placeholder("Password")
    login = page.get_by_role("button", name="Login")
    username.fill("standard_user")
    password.fill("secret_sauce")
    login.click()
    expect(page).to_have_url(re.compile("inventory"))