from selenium.webdriver.common.by import By
from pages.inventory import InventoryPage
from pages.basepage import BasePage
from config.config import TestData

class LoginPage(BasePage):
#by locators
  name=(By.ID,"user-name")
  psswd=(By.ID,"password")
  login_button=(By.NAME,"login-button")
  app_logo=(By.CSS_SELECTOR,".app_logo")
  errormsg=(By.CSS_SELECTOR,"h3[data-test='error']")
  menu_button=(By.ID,"react-burger-menu-btn")

#constructor of page class
  def __init__(self, driver):
    super().__init__(driver)
    self.driver.get(TestData.BASEURL)

    #page actions
  def get_login_page_title(self,title):
    return self.get_title(title)

  def do_login(self,username,password):
    self.do_send_keys(self.name,username)
    self.do_send_keys(self.psswd,password)
    self.do_click(self.login_button)
    return InventoryPage(self.driver)
       

