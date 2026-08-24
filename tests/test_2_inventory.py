import pytest
from config.config import TestData
from pages.inventory import InventoryPage
from pages.login import LoginPage
from tests.basetest import BaseTest

class TestHome(BaseTest):
    @pytest.mark.inventory
    def test_inventory_dropdown(self,loggedin_inventory_page:InventoryPage):
        loggedin_inventory_page.select_dropdown(loggedin_inventory_page.dropdown,TestData.DROPDOWNTEXT)
        assert loggedin_inventory_page.get_text(loggedin_inventory_page.lowest_product)==TestData.LOWESTPRODUCT
    
    @pytest.mark.inventory
    def test_productcount(self,loggedin_inventory_page):
        assert loggedin_inventory_page.get_count(loggedin_inventory_page.products)==TestData.COUNT

    @pytest.mark.smoke
    def test_add_to_cart(self,loggedin_inventory_page):
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod1)
        loggedin_inventory_page.do_click(loggedin_inventory_page.addtocart_prod2)
        cnt=loggedin_inventory_page.get_text(loggedin_inventory_page.cartbadge)
        assert int(cnt)==TestData.CARTBADGECOUNT



  