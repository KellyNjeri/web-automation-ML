from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# --- CONFIGURATION ---
chrome_driver_path = r"C:\Users\kelly\Downloads\chromedriver-win64\chromedriver-win64\chromedriver.exe" 
login_url = "https://practicetestautomation.com/practice-test-login/"
username = "student"
password = "Password123"

# --- SETUP DRIVER ---
service = Service(chrome_driver_path)
driver = webdriver.Chrome(service=service)

# --- OPEN LOGIN PAGE ---
driver.get(login_url)
driver.maximize_window()

try:
    # Wait for username input
    WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.NAME, "username"))
    ).send_keys(username)

    # Type password and submit
    driver.find_element(By.NAME, "password").send_keys(password + Keys.RETURN)

    # Wait until dashboard or success element appears
    WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.XPATH, "//h1[contains(text(),'Dashboard')]"))
    )

    print("✅ Login successful!")

except Exception as e:
    print("❌ Login failed:", e)

finally:
    time.sleep(5)
    driver.quit()
