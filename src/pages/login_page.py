from pages.base_page import BasePage
from utils.logger import get_logger

logger = get_logger(__name__)

class LoginPage(BasePage):
    def open(self,url):
        self.page.goto(url)

    def login(self,username, password):
        logger.info(f"Attempting login with user: {username}")
        
        self.page.fill("#user-name", username)
        self.page.fill("#password", password)
        self.page.click("#login-button")

    def is_logged_in(self):
        logged_in = self.page.url.endswith("inventory.html")
        if logged_in:
            logger.info("Login successful.")
        else:
            logger.error("Login failed.")
        return logged_in

    