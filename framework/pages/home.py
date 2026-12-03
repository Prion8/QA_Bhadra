from selenium.webdriver.common.by import By


class Home:
    def __init__(self,driver):
        self.driver=driver
        self.add_to_cart_button(By.ID)
        time.sleep(2)

        #incomplete