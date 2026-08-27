from config.config import TestData
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
import pytest

from pages.inventory import InventoryPage
from pages.login import LoginPage

@pytest.fixture
def setup_driver():
     #disabling notifications if any by the chrome browser
    options = Options()
    options.add_argument("--disable-notifications")

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_leak_detection": False,
        "profile.default_content_setting_values.notifications": 2
    }

    options.add_experimental_option("prefs", prefs)

    driver = webdriver.Chrome(options=options)

    driver.get(TestData.BASEURL)

    yield driver

    driver.quit()

@pytest.fixture
def loggedin_inventory_page(setup_driver):
    login_page=LoginPage(setup_driver)
    inventory_page=login_page.do_login("standard_user","secret_sauce")
    return inventory_page

