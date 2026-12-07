import re
import pytest
from playwright.sync_api import Page, expect
from login_page import LoginPage

@pytest.fixture
def logged_in_page(page: Page) -> Page:
    login_page = LoginPage(page)
    login_page.goto()
    login_page.login("standard_user", "secret_sauce")
    expect(page).to_have_url(re.compile("inventory"))
    return page