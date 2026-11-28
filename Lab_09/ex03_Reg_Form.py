from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.by import By
import time

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/automation-practice-form")

    fname = driver.find_element(By.ID, "firstName")
    lname = driver.find_element(By.ID, "lastName")
    email = driver.find_element(By.ID, "userEmail")
    number = driver.find_element(By.ID, "userNumber")

    fname.send_keys("Raheel")
    lname.send_keys("Ahmed")
    email.send_keys("raheel@gmail.com")
    number.send_keys("03949847909")


    male_Label = driver.find_element(By.XPATH, "//label[@for='gender-radio-1']")
    male_Label.click()
    time.sleep(1)


    assert fname.get_attribute("value") == "Raheel", "Name is not matched"
    assert lname.get_attribute("value") == "Ahmed", "Last Name is not matched"
    assert email.get_attribute("value") == "raheel@gmail.com", "Email is not matched"
    assert driver.find_element(By.ID, "gender-radio-1").is_selected(), "Male Radio is not selected"

    print("All fields are verify and filled successFully")
    
finally:
    driver.quit()
