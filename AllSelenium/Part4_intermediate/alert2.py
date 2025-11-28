

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.options import Options
import time

options = Options()
options.add_argument("--ignore-certificate-errors")
options.add_argument("--ignore-ssl-errors=yes")
options.add_argument("--allow-insecure-localhost")

driver = webdriver.Chrome(options=options)

# Open the webpage
driver.get("https://uitestingplayground.com/alerts")
'''
# Click the alert button
alert_button = driver.find_element(By.ID, "alertButton")
time.sleep(5)
alert_button.click()

# Wait and switch to alert
alert1 = driver.switch_to.alert
print("Alert text:", alert1.text)
time.sleep(5)
alert1.accept()



##### CLICK THE CONFIRM #######

Cnf_button = driver.find_element(By.ID, "confirmButton")
time.sleep(5)
Cnf_button.click()

#Wait and confirm alert 

alert2 = driver.switch_to.alert
print("Confirm Alert Message:", alert2.text)
time.sleep(3)
alert2.dismiss()
print("Alert Dismissed\n")

'''


######### Prompt Alert ######### 

Prmt_button = driver.find_element(By.ID, "promptButton")
time.sleep(5)
Prmt_button.click()


prompt_alert = driver.switch_to.alert

# Print alert text
print("Prompt Alert Message:", prompt_alert.text)

# Send text to prompt
prompt_alert.send_keys("MY selenium")
time.sleep(1)


# Accept the prompt
prompt_alert.accept()
print("Prompt Accepted\n")

time.sleep(5)
driver.quit()
