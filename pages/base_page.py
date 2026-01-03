import time
from selenium.webdriver.common.by import By

class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.slow_down_time = 0.3  # másodperc

    def sleep(self, multiplier=1):
        time.sleep(self.slow_down_time * multiplier)

    def open(self, url: str):
        self.driver.get(url)

    def find_by_id(self, element_id):
        return self.driver.find_element(By.ID, element_id)

    def highlight(self, element, color="yellow"):
        self.driver.execute_script(
            f"arguments[0].style.border='3px solid {color}'", element
        )

