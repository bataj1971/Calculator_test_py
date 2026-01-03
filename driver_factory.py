from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

class DriverFactory:

    @staticmethod
    def create_chrome():
        options = Options()
        options.add_argument("--start-maximized")  # látható mód

        driver = webdriver.Chrome(options=options)
        return driver

