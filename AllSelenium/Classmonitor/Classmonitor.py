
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
driver.get("https://stagelearn.classmonitor.com/")

# Fetch window title
print("Window title:", driver.title)

# Fetch current URL
print("URL:", driver.current_url)


#### Teacher login /portal #####

'''
# Enter phone number
phone = driver.find_element(By.ID, "mobile")
phone.send_keys("8319779123")
time.sleep(2)


password = driver.find_element(By.ID, "userLoginPassword")
password.click()
time.sleep(2)

# Click Continue / Submit to go to password step
submit = driver.find_element(By.ID, "btnLogin")
submit.click()
time.sleep(2)

password = driver.find_element(By.ID, "txtPassword")
password.send_keys("12345678")
time.sleep(2)

submit = driver.find_element(By.ID, "btnSubmit")
submit.click()
time.sleep(2)
'''


# ###classmonitor ####

driver.find_element(By.ID, "productMenu").click()
time.sleep(2)

# Scroll and click Playgroup Learning Kit
playgroup = driver.find_element(By.XPATH, "//h4[text()='Playgroup Learning Kit']")
driver.execute_script("arguments[0].scrollIntoView(true);", playgroup)
time.sleep(1)

driver.execute_script("arguments[0].click();", playgroup)
time.sleep(2)

# Scroll to Buy Now button
buy_now = driver.find_element(By.XPATH, "//div[contains(@class,'buykit-btn')]")
driver.execute_script("arguments[0].scrollIntoView(true);", buy_now)
time.sleep(1)

# Click Buy Now
driver.execute_script("arguments[0].click();", buy_now)

time.sleep(5)
driver.quit()