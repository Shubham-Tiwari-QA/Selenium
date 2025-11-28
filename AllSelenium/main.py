from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

import time

service = Service(executable_path="C:\\Selenium\\chromedriver.exe")
driver = webdriver.Chrome(service=service)

driver.get("https://www.google.com")


# Locate the Google search box
input_element = driver.find_element(By.CLASS_NAME, "gLFyf")
input_element.send_keys("Tech" + Keys.ENTER)

time.sleep(10)


