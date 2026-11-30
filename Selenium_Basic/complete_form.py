from selenium import webdriver  #import webdriver

from selenium.webdriver.common.by import By

import time

# from selenium.webdriver.support.ui import WebDriverWait  #WebDriverWait is class
# from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()  #initalize whroe with wedbdriver

time.sleep(1)   #timer set to 1sec after 1 sec google open

driver.maximize_window()  #maximize window

url="https://formy-project.herokuapp.com/form"

driver.get(url)

firstname= driver.find_element(By.ID,"first-name")

lastname=driver.find_element(By.ID,"last-name")

jobtitle=driver.find_element(By.ID,"job-title")

education=driver.find_element(By.ID,"radio-button-1")

sex=driver.find_element(By.ID,"checkbox-1")

firstname.send_keys("Ross")

lastname.send_keys("koss")

jobtitle.send_keys("QA Tester")

education.click()

time.sleep(2)

driver.quit()