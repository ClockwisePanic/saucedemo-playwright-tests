from playwright.sync_api import Page, Locator

class CheckoutYourInfoPage:
    def __init__(self, page: Page):
        self.page = page
        self.header = page.get_by_text("Checkout: Your Information")
        self.first_name = page.get_by_placeholder("First Name")
        self.last_name = page.get_by_placeholder("Last Name")
        self.postal_code = page.get_by_placeholder("Zip/Postal Code")
        self.continue_button = page.get_by_role("button", name = "Continue")
        self.cancel_button = page.get_by_role("button", name = "Cancel")
        self.error_message = page.locator("[data-test='error']")

    def fill_info(self, first_name, last_name, postal_code):
        self.first_name.fill(first_name)
        self.last_name.fill(last_name)
        self.postal_code.fill(postal_code)
