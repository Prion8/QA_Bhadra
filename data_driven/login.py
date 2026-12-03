import csv
from selenium import webdriver
from selenium.webdriver.common.by import By
import time

login_url="https://www.saucedemo.com/"
username_locator=(By.ID,"user-name")
password_locator=(By.ID,"password")
login_button_locator=(By.ID,"login-button")

driver=webdriver.Chrome()

def login_test(username,password):
    driver.get(login_url)

    #username field
    driver.find_element(*username_locator).clear()
    driver.find_element(*username_locator).send_keys(username)
    time.sleep(1)

    #password field
    driver.find_element(*password_locator).clear()
    driver.find_element(*password_locator).send_keys(password)
    time.sleep(1)

    #login button
    driver.find_element(*login_button_locator).click()
    time.sleep(5)

with open("user.csv", newline="") as csvfile:
    reader=csv.DictReader(csvfile)
    for row in reader:
        username=row["username"]
        password=row["password"]
        login_test(username,password)
        
time.sleep(5)

driver.quit()
