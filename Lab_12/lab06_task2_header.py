from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://www.python.org")
    time.sleep(2)

    # Header section locate karke sirf uska screenshot lein
    header = driver.find_element(By.TAG_NAME, "header")
    header.screenshot("python_header.png")
    print("Saved: python_header.png")
finally:
    driver.quit()