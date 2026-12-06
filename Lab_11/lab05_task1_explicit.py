from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/dynamic-properties")

    # 1. Button jo 5 seconds baad clickable hota hai
    enable_btn = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    enable_btn.click()
    print("1. 'enableAfter' button clickable hone par click ho gaya.")

    # 2. Button jiska color change hota hai
    color_btn = wait.until(EC.visibility_of_element_located((By.ID, "colorChange")))
    print("2. 'colorChange' button visible hai, text:", color_btn.text)

    # 3. Button jo 5 seconds baad screen par appear hota hai
    visible_btn = wait.until(EC.visibility_of_element_located((By.ID, "visibleAfter")))
    visible_btn.click()
    print("3. 'visibleAfter' button appear hone par click ho gaya.")

    print("\nPASS: Saare dynamic elements Explicit Wait se handle ho gaye!")

finally:
    driver.quit()