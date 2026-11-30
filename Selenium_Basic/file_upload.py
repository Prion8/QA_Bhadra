from selenium import webdriver  #import webdriver

from selenium.webdriver.common.by import By

import time

# from selenium.webdriver.support.ui import WebDriverWait  #WebDriverWait is class
# from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()  #initalize whroe with wedbdriver

time.sleep(1)   #timer set to 1sec after 1 sec google open

driver.maximize_window()  #maximize window

url="https://formy-project.herokuapp.com/fileupload"

driver.get(url)

file_upload=driver.find_element(By.ID,"file-upload-field")

file_upload.send_keys(r"D:\QaPy\Selenium_Basic\demo.txt")

# file_upload.send_keys=(r"D:\QaPy\Selenium_Basic\demo.txt")

# file_upload.send_keys=(r"D:\QaPy\Selenium_Basic\demo.txt")


time.sleep(2)

driver.quit()
