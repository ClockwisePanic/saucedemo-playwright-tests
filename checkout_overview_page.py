from playwright.sync_api import Page, Locator

class CheckoutOverviewPage:
    def __init__ (self, page: Page):
        self.page = page
        self.header = page.get_by_text("Checkout: Overview")
        self.cancel_button = page.get_by_role("button", name = "Cancel")
        self.finish_button = page.get_by_role("button", name = "Finish")
                