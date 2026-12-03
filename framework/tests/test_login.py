from selenium import webdriver
import pytest
from pages.login import Loginpage

# @pytest.fixture()

# def driver():
#     driver=webdriver.Chrome()
#     driver.maximize_window()
#     yield driver
#     driver.quit()

@pytest.mark.parametrize("username, password",
    [("standard_user","secret_sauce"),
     ("locked_out_user","secret_sauce"),
     ("problem_user","secret sauce"),
     ("invalid_user","invalid password")
     ])

def test_login(driver, username, password):
    login=Loginpage(driver)
    login.open_url("https://www.saucedemo.com/")
    login.enter_username(username)
    login.enter_password(password)
    login.click_login()

    # assert"inventory" in driver.current_url,"Login Failed"

# def test_invalid_login(driver):
#     login=Loginpage(driver)
#     login.open_url("https://www.saucedemo.com/")
#     login.enter_username("invalid_username")
#     login.enter_password("invalid_password")
#     login.click_login()
    # error_message=login.get_error_message()
    # assert error_message=="Epic sadface: Username and password do not match any user in this service"



# to run the code pytest test_login.py      python -m pytest test_login.py