from selenium import webdriver
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/checkboxes")
    time.sleep(1)
    
    check_box1 = driver.find_element(By.XPATH, "//form[@id='checkboxes']/input[1]")
    print("checkBox", check_box1.get_attribute("type"))
    print("Before check the checkbox",check_box1.is_selected())
    
    check_box1.click()
    
    print("Afert clicked the check box",check_box1.is_selected())
    
    
    
    
finally:
    driver.quit()