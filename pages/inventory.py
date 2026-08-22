from selenium.webdriver.common.by import By
from pages.cartpage import CartPage
from pages.basepage import BasePage
from config.config import TestData

class InventoryPage(BasePage):
    # by locators
    dropdown=(By.CSS_SELECTOR,".product_sort_container")
    lowest_product=(By.XPATH,"//div[normalize-space()='Sauce Labs Onesie']")
    products=(By.XPATH,"//*[@class='inventory_item_description']")
    addtocart_prod1=(By.CSS_SELECTOR,"#add-to-cart-sauce-labs-backpack")
    addtocart_prod2=(By.CSS_SELECTOR,"#add-to-cart-sauce-labs-fleece-jacket")
    cartbadge=(By.CSS_SELECTOR,".shopping_cart_badge")
    carticon=(By.CSS_SELECTOR,".shopping_cart_link")

    def go_to_cart(self):
        self.driver.find_element(*self.carticon).click()
        return CartPage(self.driver)