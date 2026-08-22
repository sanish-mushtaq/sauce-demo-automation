from pages.basepage import BasePage
from selenium.webdriver.common.by import By
from config.config import TestData

class CheckoutPage(BasePage):

    firstname=(By.ID,"first-name")
    lastname=(By.ID,"last-name")
    postalcode=(By.ID,"postal-code")
    cont_button=(By.ID,"continue")
    error=(By.CSS_SELECTOR,"h3[data-test='error']")
    total=(By.CSS_SELECTOR,".summary_total_label")
    finish_button=(By.ID,"finish")
    success=(By.CSS_SELECTOR,".complete-header")
    title=(By.CSS_SELECTOR,".title")


    