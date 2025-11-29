from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

# Set Chrome options
options = Options()
options.add_argument("--ignore-certificate-errors")
options.add_argument("--ignore-ssl-errors=yes")
options.add_argument("--allow-insecure-localhost")

# Initialize Chrome browser with options
driver = webdriver.Chrome(options=options)

# Open the webpage
driver.get("https://duckduckgo.com/")

# Fetch window title
print("Window title:", driver.title)

# Fetch current URL
print("URL:", driver.current_url)

seach = driver.find_element(By.ID,"searchbox_input")
seach.send_keys("selenium")

SearchBtn = driver.find_element(By.XPATH, "//button[@aria-label='Search']")
SearchBtn.click()


time.sleep(5)
driver.quit()
