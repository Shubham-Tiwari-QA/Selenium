from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Initialize Chrome browser
driver = webdriver.Chrome()

# Open the webpage
driver.get("https://dmytro-ch21.github.io/html/web-elements.html")
time.sleep(2)

# Find dropdown
dropdown = driver.find_element(By.ID, "custom-select")


# Scroll dropdown into view
driver.execute_script("arguments[0].scrollIntoView(true);", dropdown)
time.sleep(1)

# Click dropdown
dropdown.click()
time.sleep(1)


# Select "Red"
option_red = driver.find_element(By.XPATH, "//div[@class='custom-options']/div[text()='Red']")
option_red.click()
time.sleep(5)

dropdown.click()
option_Blue = driver.find_element(By.XPATH, "//div[@class='custom-options']/div[text()='Blue']")
option_Blue.click()


time.sleep(5)
driver.quit()