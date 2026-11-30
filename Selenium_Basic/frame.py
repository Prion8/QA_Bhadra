from selenium import webdriver  #import webdriver

from selenium.webdriver.common.by import By

import time

# from selenium.webdriver.support.ui import WebDriverWait  #WebDriverWait is class
# from selenium.webdriver.support import expected_conditions as EC

driver=webdriver.Chrome()  #initalize whroe with wedbdriver

time.sleep(1)   #timer set to 1sec after 1 sec google open

driver.maximize_window()  #maximize window

url="https://demoqa.com/frames"

driver.get(url)

time.sleep(2)

driver.execute_script("window.scrollBy(0,300)")
time.sleep(2)

frame2=driver.find_element(By.ID,"frame2")

driver.switch_to.frame(frame2)
time.sleep(2)

driver.execute_script("window.scrollBy(50,50)")
time.sleep(2)

driver.quit()