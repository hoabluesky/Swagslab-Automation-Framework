from pages.base_page import BasePage
from playwright.sync_api import expect
from utils.logger import get_logger

logger = get_logger(__name__)

class CartPage(BasePage):
    def assert_item_in_cart(self, item_name):
        logger.info(f"Checking if {item_name} is in cart")

        item = self.page.locator(
            '[data-test="inventory-item-name"]',
            has_text=item_name
        )
        expect(item).to_be_visible()
        logger.info(f"Found {item_name} is in cart")
       

