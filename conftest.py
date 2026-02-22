import pytest
from config.settings import BASE_URL, DEFAULT_USERNAME, DEFAULT_PASSWORD
from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage

@pytest.fixture
def login_page(page):
    login = LoginPage(page)
    login.open(BASE_URL)
    return login

@pytest.fixture
def inventory_page(page, login_page):
    login_page.login(DEFAULT_USERNAME, DEFAULT_PASSWORD)
    return InventoryPage(page)

@pytest.fixture
def cart_page(page):
    return CartPage(page)

import os

@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item):
    outcome = yield
    report = outcome.get_result()

    # Only take screenshot if test failed
    if report.when == "call" and report.failed:

        # Get Playwright page fixture
        page = item.funcargs.get("page", None)

        if page:
            os.makedirs("reports/screenshots", exist_ok=True)

            screenshot_path = f"reports/screenshots/{item.name}.png"
            page.screenshot(path=screenshot_path, full_page=True)