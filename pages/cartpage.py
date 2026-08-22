from selenium.webdriver.common.by import By
from pages.basepage import BasePage
from config.config import TestData
from pages.checkout import CheckoutPage

class CartPage(BasePage):
    cartproducts=(By.CSS_SELECTOR,"div[class='inventory_item_name']")
    cartproductprice=(By.XPATH,"//div[@class='inventory_item_price']")

    def get_prod_price(self):
        return self.get_all_texts(self.cartproductprice)    

    def go_to_checkout(self):
        self.driver.find_element(By.ID,"checkout").click()    
        return CheckoutPage(self.driver)