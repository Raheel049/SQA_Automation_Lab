from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

driver = webdriver.Chrome()

try:
    driver.get("https://the-internet.herokuapp.com/dropdown")
    dropdown_element = driver.find_element(By.ID, "dropdown")
    print(dropdown_element.get_attribute("type"))
    
    dropdown = Select(dropdown_element)
    
    dropdown.select_by_visible_text("Option 1")
    print("Select by visible text:", dropdown.first_selected_option.text)
    time.sleep(2)
    
    dropdown.select_by_index("2")
    print("selected by index no: ", dropdown.first_selected_option.text)
    time.sleep(1)    
    
    dropdown.select_by_value("1")
    print("Select by value: ", dropdown.first_selected_option.text)
    time.sleep(1)
    
    print("All test pass")
    
finally:
    driver.quit()