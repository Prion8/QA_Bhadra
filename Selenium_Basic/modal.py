from selenium import webdriver  #import webdriver

from selenium.webdriver.common.by import By

import time

# from selenium.webdriver.support.ui import WebDriverWait  #WebDriverWait is class
# from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()  #initalize whroe with wedbdriver

time.sleep(1)   #timer set to 1sec after 1 sec google open

driver.maximize_window()  #maximize window

url="https://formy-project.herokuapp.com/modal"

driver.get(url)

time.sleep(2)

open_model=driver.find_element(By.ID,"modal-button")

open_model.click()

