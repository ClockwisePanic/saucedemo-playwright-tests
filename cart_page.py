from playwright.sync_api import Page, Locator

class CartPage:
    def __init__(self, page: Page):
        self.page = page
        self.items = page.locator(".cart_item")
        self.header = page.get_by_text("Your Cart")
        self.cart_badge = page.locator(".shopping_cart_badge")
        self.checkout_button = page.get_by_role("button", name = "Checkout")
        self.continue_shopping = page.get_by_role("button", name = "continue-shopping")

    def item(self, product_name: str) -> Locator:
        return self.items.filter(has_text = product_name)

    def remove(self, product_name: str) -> None:
        self.item(product_name).get_by_role("button", name = "remove").click()
