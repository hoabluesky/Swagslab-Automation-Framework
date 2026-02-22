from pages.base_page import BasePage

class InventoryPage(BasePage):
    def add_item_to_cart(self, item_name):
        product = self.page.locator(".inventory_item").filter(
            has_text=item_name
        )
        product.locator("button", has_text="Add to cart").click()

    def go_to_cart(self):
        self.page.click(".shopping_cart_link")