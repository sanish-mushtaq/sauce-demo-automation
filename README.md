#SauceDemo End-toEnd Automation Testing

##    Project Overview

This is an **end-to-end UI automation framework** developed using **Python,Selenium Webdriver, and Pytest**.

This project focuses on testing critical user journey of the SauceDemo e-commerce application using a **risk-based testing approach**.

The main business flow covered is:

**Login --> Product Selection --> Add to Cart --> Cart Validation --> Checkout --> Order Placement**

The framework also includes positive testing, negative testing, parametrized test data, Page Object Model (POM), Pytest fixtures, configuration management and bug documentation.

-------------

##    Testing Objective

The primary objective of this project is to automate and validate the application's most critical business workflows.

A risk-based approach was followed by prioritizing functionality where failures would have the highest impact on the users ability to complete a purchase.

##    High-Priority Areas Tested

- User Login
- Invalid Login Scenarios
- Product Selection
- Add to Cart
- Cart Validation
- Product Price Validation
- Checkout Information
- Invalid Checkout Data
- Order Placement
- End-To-End Purchase Flow

---

#   Technologies Used

TECHNOLOGY                                                         PURPOSE

Python                                                           Programming Language

Selenium Webdriver                                               Browser Automation

Pytest                                                           Test Framework

Page Object Model                                                Framework Design Pattern

Pytest Fixtures                                                  Test setup and Reusability

Parametrization                                                  Data Driven Testing

Git                                                              Version Control

GitHub                                                           Project Repository



##     Framework Architecture

The project follows the  **Page Object Model (POM)** design pattern.

Each application page has its own Python class containing relevant locators and page actions.

##     Project Structure

'''text
SauceDemo-automation/
|
|___ bugs/
|    |___ BUG1/
|    |___ BUG2/
|    |___ BUG3/
|
|___ config/
|   |___ __init__.py
|   |___ config.py
|
|___ pages/
|   |___ basepage.py
|   |___ login.py
|   |___ inventory.py
|   |___ cartpage.py
|   |___ checkout.py
|
|
|___ tests/
|   |___ basetest.py
|   |___ conftest.py
|   |___ test_1_login.py
|   |___ test_2_inventory.py
|   |___ test_3_cart.py
|   |___ test_4_checkout.py
|
|
|___ pytest.ini
|___ .gitignore
|___ README.md