from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Initialize Chrome browser
driver = webdriver.Chrome()

# Open the webpage
driver.get("https://dmytro-ch21.github.io/htmlweb/-elements.html")

#fetch windpow title
print("window title:",driver.title)

#fetch the URL
print("url:",driver.current_url)

# Locate checkboxes
ford_checkedbox  = driver.find_element(By.ID, "option1")
if not ford_checkedbox .is_selected():
  ford_checkedbox.click()
    
BMW_checkedbox = driver.find_element(By.ID, "option2")
if not BMW_checkedbox .is_selected():
   BMW_checkedbox.click()

  
# Click the checkboxes

time.sleep(1)

# Verify selection
print("Is Ford selected:", ford_checkedbox.is_selected())
print("Is BMW selected :", BMW_checkedbox.is_selected())
time.sleep(10)
driver.quit()