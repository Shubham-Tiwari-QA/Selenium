from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Initialize Chrome browser
driver = webdriver.Chrome()

# Open the webpage
driver.get("https://demo.guru99.com/V4/index.php")

#fetch windpow title
print("window title:",driver.title)

#fetch the URL
print("url:",driver.current_url)

login_butn = driver.find_element(By.NAME, "btnLogin")
time.sleep(3)
login_butn.click()

# Switch to alert
alert1 = driver.switch_to.alert
print("No alert found", alert1.text)
alert1.accept()

time.sleep(10)
driver.quit()