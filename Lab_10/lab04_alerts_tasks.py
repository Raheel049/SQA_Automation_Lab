from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

driver = webdriver.Chrome()
wait = WebDriverWait(driver, 10)

try:
    driver.maximize_window()
    driver.get("https://demoqa.com/alerts")

    # Task 1A: Simple Alert (Accept)
    driver.find_element(By.ID, "alertButton").click()
    wait.until(EC.alert_is_present())
    simple_alert = driver.switch_to.alert
    print("1. Simple Alert Text:", simple_alert.text)
    simple_alert.accept()

    # Task 1B & Task 2: Confirm Dialog (Dismiss & Capture Result)
    driver.find_element(By.ID, "confirmButton").click()
    wait.until(EC.alert_is_present())
    confirm_alert = driver.switch_to.alert
    print("2. Confirm Alert Text:", confirm_alert.text)
    confirm_alert.dismiss()  # Cancel click karega

    confirm_result = driver.find_element(By.ID, "confirmResult").text
    print("   Confirm Page Result:", confirm_result)
    assert "Cancel" in confirm_result, "Confirm dismiss verify nahi hua!"

    # Task 1C & Task 3: Prompt Dialog (Enter Name & Verify)
    my_name = "Raheel"
    driver.find_element(By.ID, "promtButton").click()
    wait.until(EC.alert_is_present())
    prompt_alert = driver.switch_to.alert
    print("3. Prompt Alert Text:", prompt_alert.text)
    prompt_alert.send_keys(my_name)
    prompt_alert.accept()

    prompt_result = driver.find_element(By.ID, "promptResult").text
    print("   Prompt Page Result:", prompt_result)
    assert my_name in prompt_result, f"Name '{my_name}' result mein nahi mila!"

    print("\nPASS: Lab 04 ke teeno tasks successfully complete ho gaye!")

finally:
    driver.quit()