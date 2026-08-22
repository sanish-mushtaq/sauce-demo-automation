from selenium.webdriver import ActionChains
from selenium.webdriver.support.ui import Select, WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# this page contains all the generic utilities for all pages

class BasePage():
    def __init__(self,driver):
        self.driver=driver

    def do_click(self,by_locator):
        WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(by_locator)).click()

    def do_send_keys(self,by_locator,text):
        WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(by_locator)).send_keys(text)


    def get_text(self,by_locator):
        element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(by_locator))
        return element.text


    def get_all_texts(self,by_locator):
        elements=WebDriverWait(self.driver,10).until(EC.visibility_of_all_elements_located(by_locator))
        return [element.text for element in elements]


    def is_visible(self,by_locator):
        element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(by_locator))
        return bool(element)

    def get_title(self,title):
        WebDriverWait(self.driver,10).until(EC.title_is(title))
        return self.driver.title

    def select_dropdown(self,by_locator,text):
        element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(by_locator))
        Select(element).select_by_visible_text(text)

    def get_count(self,by_locator):
        element=WebDriverWait(self.driver,10).until(EC.visibility_of_element_located(by_locator))
        return(len(self.driver.find_elements(*by_locator)))


    def is_element_present(self, locator):
        return len(self.driver.find_elements(*locator)) > 0