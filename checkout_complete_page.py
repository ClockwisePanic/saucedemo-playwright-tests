from playwright.sync_api import Page, Locator

class CheckoutCompletePage:
    def __init__(self, page: Page)-> None:
        self.page = page
        self.header = page.get_by_text("Checkout: Complete!")