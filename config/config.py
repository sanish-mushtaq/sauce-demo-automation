class TestData:                  
    BASEURL="https://www.saucedemo.com/"
    LOGINDATA=[
                ("standard_user","secret_sauce","valid"),
                ("problem_user","secret_sauce","valid"),
                ("locked_out_user","secret_sauce","invalid"),
                ("performance_glitch_user","secret_sauce","valid"),
                ("error_user","secret_sauce","valid"),
                ("visual_user","secret_sauce","valid"),
                ("","","invalid"),
                ("standard_user","123","invalid")


    ]

    LOGIN_PAGE_TITLE="Swag Labs"
    APPLOGO="Swag Labs"
    ERRORTEXT="Epic sadface: Username and password do not match any user in this service"
    

    #INVENTORY PAGE
    DROPDOWNTEXT="Price (low to high)"
    LOWESTPRODUCT="Sauce Labs Onesie"
    COUNT=6
    CARTBADGECOUNT=2

    #CART PAGE
    cartproductcount=2
    PRICES=["$29.99","$49.99"]

    #CHECKOUT PAGE
    CHECKOUTDATA=[("sany","mushtaq","19002","valid"),
                 ("","","","invalid"),
                 ("","sany","1234","invalid"),
                 ("sany","","1234","invalid"),
                 ("1234","3456","5678","invalid"),
                 ("sany@123","sany","sany","invalid")
                
    ]
    PRICETOTAL="86.38"
    YOURINFOTITLE="Checkout: Your Information"
    SUCCESSFUL_ORDER_MSG="Thank you for your order!"
    FAILED_ORDER_MSG="order not placed"
