import time
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

# --- PART A: Implicit Wait Timing ---
driver1 = webdriver.Chrome()
try:
    driver1.implicitly_wait(10)
    driver1.get("https://demoqa.com/dynamic-properties")

    start_imp = time.time()
    # 'visibleAfter' 5 seconds baad DOM mein aata hai
    btn1 = driver1.find_element(By.ID, "visibleAfter")
    end_imp = time.time()
    print(f"Implicit Wait ne element locate karne mein {end_imp - start_imp:.2f} seconds liye.")
finally:
    driver1.quit()

# --- PART B: Explicit Wait Timing ---
driver2 = webdriver.Chrome()
try:
    driver2.get("https://demoqa.com/dynamic-properties")
    wait = WebDriverWait(driver2, 10)

    start_exp = time.time()
    # 'enableAfter' pehle se DOM mein hota hai lekin 5 sec baad clickable hota hai
    btn2 = wait.until(EC.element_to_be_clickable((By.ID, "enableAfter")))
    end_exp = time.time()
    print(f"Explicit Wait ne button clickable hone mein {end_exp - start_exp:.2f} seconds liye.")
finally:
    driver2.quit()