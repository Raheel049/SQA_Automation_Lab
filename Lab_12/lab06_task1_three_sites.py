from selenium import webdriver
import time

websites = {
    "python": "https://www.python.org",
    "wikipedia": "https://www.wikipedia.org",
    "selenium": "https://www.selenium.dev"
}

driver = webdriver.Chrome()

try:
    driver.maximize_window()
    for name, url in websites.items():
        driver.get(url)
        time.sleep(2)
        filename = f"{name}_page.png"
        driver.save_screenshot(filename)
        print(f"Saved: {filename}")
finally:
    driver.quit()