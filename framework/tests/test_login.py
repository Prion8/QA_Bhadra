from selenium import webdriver
import pytest
from pages.login import Loginpage

@pytest.fixture()

def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_login(driver):
    login=Loginpage(driver)
    login.open_url("https://www.saucedemo.com/")
    login.enter_username("standard_user")
    login.enter_password("secret_sauce")
    login.click_login()

def test_invalid_login(driver):
    login=Loginpage(driver)
    login.open_url("https://www.saucedemo.com/")
    login.enter_username("invalid_username")
    login.enter_password("invalid_password")
    login.click_login()
    # error_message=login.get_error_message()
    # assert error_message=="Epic sadface: Username and password do not match any user in this service"



# to run the code pytest test_login.py      python -m pytest test_login.py