from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from .base_page import BasePage

class CalculatorPage(BasePage):

    SCREEN_ID = "screentext"

    def press(self, element_id: str):
        btn = self.find_by_id(element_id)
        self.highlight(btn)
        self.sleep()
        btn.click()
        self.sleep()

    def press_sequence(self, element_ids):
        for element_id in element_ids:
            self.press(element_id)

    def get_screen_text(self) -> str:
        screen = self.find_by_id(self.SCREEN_ID)
        return screen.text

    def wait_for_screen(self, expected: str, timeout=3):
        wait = WebDriverWait(self.driver, timeout)
        wait.until(lambda d: self.get_screen_text() == expected)

