import re
from playwright.sync_api import Page, expect
from login_page import LoginPage

def test_title(page: Page):
    page.goto("https://www.saucedemo.com")
    expect(page).to_have_title("Swag Labs")

def test_login_page(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")

    expect(page).to_have_url(re.compile("inventory"))

def test_login_wrong_password(page: Page):
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "bad_sauce")

    expect(login_page.error_message).to_contain_text("do not match")
    expect(page).not_to_have_url(re.compile("inventory"))