import pytest
from config.config import TestData
from pages.login import LoginPage
from tests.basetest import BaseTest

class TestLogin(BaseTest):
    def test_loginpage_title(self):
        self.loginpage=LoginPage(self.driver)
        title=self.loginpage.get_title(TestData.LOGIN_PAGE_TITLE)
        assert title==TestData.LOGIN_PAGE_TITLE

    @pytest.mark.smoke
    @pytest.mark.parametrize("username,password,validity",TestData.LOGINDATA)
    def test_login(self,username,password,validity):
        self.loginpage=LoginPage(self.driver)
        self.loginpage.do_login(username,password)
        if validity=="valid":
         assert self.loginpage.is_visible(self.loginpage.menu_button)

        else:
          assert self.loginpage.is_visible(self.loginpage.errormsg)
          assert "Epic sadface" in self.loginpage.get_text(self.loginpage.errormsg)
        

   


               
