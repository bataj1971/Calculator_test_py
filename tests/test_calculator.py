import unittest
from driver_factory import DriverFactory
from pages.calculator_page import CalculatorPage

class CalculatorTest(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.driver = DriverFactory.create_chrome()
        cls.calc = CalculatorPage(cls.driver)

    @classmethod
    def tearDownClass(cls):
        cls.driver.quit()

    def test_enter_123(self):
        self.calc.open("https://dev.batajozsef.hu/demo/calculator_js/")
        self.calc.press_sequence(["1", "2", "3"])

        self.calc.wait_for_screen("123")
        result = self.calc.get_screen_text()

        self.assertEqual(result, "123")

    def test_add_12_and_24(self):
        self.calc.open("https://dev.batajozsef.hu/demo/calculator_js/")
        self.calc.press_sequence(["1", "2", "plus", "2", "4", "equal"])

        self.calc.wait_for_screen("36")
        result = self.calc.get_screen_text()

        self.assertEqual(result, "36")


if __name__ == "__main__":
    unittest.main()

