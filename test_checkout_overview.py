import re
from playwright.sync_api import Page, expect
from checkout_overview_page import CheckoutOverviewPage
from cart_page import CartPage
from checkout_complete_page import CheckoutCompletePage

def test_checkout_overview(checkout_info_filled: Page)-> None:
    overview = CheckoutOverviewPage(checkout_info_filled)
    expect(overview.header).to_be_visible
    expect(overview.item("Swag Labs Backpact")).to_be_visible
    expect(overview.item("Swag Labs Onesie")).to_be_visible

def test_cancel_button(checkout_info_filled: Page)-> None:
    overview = CheckoutOverviewPage(checkout_info_filled)
    overview.cancel_button.click()

    cart = CartPage(checkout_info_filled)
    expect(cart.header).to_be_visible

def test_finish_button(checkout_info_filled: Page)-> None:
    overview = CheckoutOverviewPage(checkout_info_filled)
    overview.finish_button.click()

    complete = CheckoutCompletePage(checkout_info_filled)
    expect(complete.header).to_be_visible()