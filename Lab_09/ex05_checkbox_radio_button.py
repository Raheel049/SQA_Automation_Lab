from selenium import webdriver
from selenium.webdriver.common.by import By
import time


driver = webdriver.Chrome()
try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")
    
    radio_btn = driver.find_element(By.XPATH, "//div[@id='genterWrapper']//input[1]")
    print(radio_btn.get_attribute("type"))
    print(radio_btn.is_selected())
    
    radio_btn.click()
    
    print(radio_btn.is_selected())
    print(radio_btn.get_attribute("value"))
    

finally:
    driver.quit()
