import pytest
from config.config import TestData
from pages.login import LoginPage
from pages.cartpage import CartPage
from tests.basetest import BaseTest

class TestCart(BaseTest):
    def test_cartproducts_count(self,loggedin_inventory_page):
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod1)
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod2)
        cart=loggedin_inventory_page.go_to_cart()
        assert cart.get_count(cart.cartproducts)==(TestData.cartproductcount)

    def test_cartprod_price(self,loggedin_inventory_page):
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod1)
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod2)
        cart=loggedin_inventory_page.go_to_cart()
        actualprice=cart.get_prod_price()
        assert actualprice==TestData.PRICES





