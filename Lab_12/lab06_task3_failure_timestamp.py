import unittest
from datetime import datetime
from selenium import webdriver

class FailureScreenshotTest(unittest.TestCase):
    def setUp(self):
        self.driver = webdriver.Chrome()
        self.driver.maximize_window()

    def save_failure_screenshot(self, test_name):
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"FAIL_{test_name}_{timestamp}.png"
        self.driver.save_screenshot(filename)
        print(f"Test Failed! Screenshot saved: {filename}")

    def test_intentional_fail_title(self):
        try:
            self.driver.get("https://www.google.com")
            # Jan boojh kar ghalat title check kar rahe hain taake failure screenshot test ho
            self.assertIn("Amazon", self.driver.title)
        except AssertionError:
            self.save_failure_screenshot("test_intentional_fail_title")
            raise

    def tearDown(self):
        self.driver.quit()

if __name__ == "__main__":
    unittest.main()