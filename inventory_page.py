from playwright.sync_api import Page

class InventoryPage:
    def __init__(self, page: Page) -> None:
        self.page = page
        self.header = page.get_by_text("Products")
        self.cart_button = page.locator(".shopping_cart_link")

    def add_to_cart(self, product_name: str)-> None:
        product = self.page.locator(".inventory_item").filter(has_text = product_name)
        product.get_by_role("button", name = "add to cart").click()

    def open_cart(self) -> None:
        self.cart_button.click()