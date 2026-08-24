import pytest
import time
from config.config import TestData
from pages.login import LoginPage
from tests.basetest import BaseTest
from pages.cartpage import CartPage
from pages.checkout import CheckoutPage

class TestCheckout(BaseTest):

    @pytest.mark.smoke
    @pytest.mark.parametrize("firstnme,lastnme,pin,validity",TestData.CHECKOUTDATA)
    def test_checkoutinfo(self,loggedin_inventory_page,firstnme,lastnme,pin,validity):
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod1)
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod2)
        cart=loggedin_inventory_page.go_to_cart()
        checkout=cart.go_to_checkout()
        checkout.do_send_keys(checkout.firstname,firstnme)
        checkout.do_send_keys(checkout.lastname,lastnme)
        checkout.do_send_keys(checkout.postalcode,pin)
        checkout.do_click(checkout.cont_button)
        error_present=checkout.is_element_present(checkout.error)
        if validity=="valid":
            assert not (error_present)
        else:
            assert (error_present)


    def test_total_price(self,loggedin_inventory_page):
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod1)
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod2)
        cart=loggedin_inventory_page.go_to_cart()
        checkout=cart.go_to_checkout()
        checkout.do_send_keys(checkout.firstname,"john")
        checkout.do_send_keys(checkout.lastname,"logan")
        checkout.do_send_keys(checkout.postalcode,"1234")
        checkout.do_click(checkout.cont_button)
        assert TestData.PRICETOTAL in checkout.get_text(checkout.total)

    @pytest.mark.smoke
    def test_checkout(self,loggedin_inventory_page):
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod1)
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod2)
        cart=loggedin_inventory_page.go_to_cart()
        checkout=cart.go_to_checkout()
        checkout.do_send_keys(checkout.firstname,"john")
        checkout.do_send_keys(checkout.lastname,"logan")
        checkout.do_send_keys(checkout.postalcode,"1234")
        checkout.do_click(checkout.cont_button)
        checkout.do_click(checkout.finish_button)
        assert TestData.SUCCESSFUL_ORDER_MSG in checkout.get_text(checkout.success)
        
        


    def test_checkout_with_emptycart(self,loggedin_inventory_page):
        cart=loggedin_inventory_page.go_to_cart()
        checkout=cart.go_to_checkout()
        checkout.do_send_keys(checkout.firstname,"john")
        checkout.do_send_keys(checkout.lastname,"logan")
        checkout.do_send_keys(checkout.postalcode,"1234")
        checkout.do_click(checkout.cont_button)
        checkout.do_click(checkout.finish_button)
        assert TestData.FAILED_ORDER_MSG in checkout.get_text(checkout.success)
