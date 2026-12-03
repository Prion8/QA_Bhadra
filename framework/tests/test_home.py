from selenium import webdriver
import pytest
from pages.home import Home
from pages.login import Loginpage

@pytest.fixture()

def driver():
    driver=webdriver.Chrome()
    driver.maximize_window()
    yield driver
    driver.quit()

def test_home(driver):
    obj=Loginpage(driver)
    obj.open_url("https://www.saucedemo.com/")
    obj.enter_username("invalid_username")
    obj.enter_password("invalid_password")
    obj.click_login()
    home=Home(driver)

    home.click_add_to_cart()

    #incomplete
