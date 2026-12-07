from playwright.sync_api import Page, Locator

class CheckoutOverviewPage:
    def __init__ (self, page: Page):
        self.page = page
        self.header = page.get_by_text("Checkout: Overview")
        self.items = page.locator(".cart_item")
        self.cancel_button = page.get_by_role("button", name = "Cancel")
        self.finish_button = page.get_by_role("button", name = "Finish")

    def item(self, product_name: str) -> Locator:
        return self.items.filter(has_text = product_name)
                