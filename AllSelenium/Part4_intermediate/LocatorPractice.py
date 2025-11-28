from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.common.by import By
import time

# Step 1: Open Chrome browser
service = Service(executable_path="C:\\Selenium\\chromedriver.exe")
driver = webdriver.Chrome(service=service)

'''
# Step 2: Navigate to practice.expandtesting login page
driver.get("https://practice.expandtesting.com/login")
print("https://practice.expandtesting.com/")
time.sleep(1)

username = driver.find_element(By.ID, "username")
username.send_keys("practice")
time.sleep(1)


Password = driver.find_element(By.ID, "password")
Password.send_keys("SuperSecretPassword!")
time.sleep(1)


#login=driver.find_element(By.ID,"submit-login")
login = driver.find_element(By.XPATH, "//button[contains(@class,'btn-primary')]")
login.click()
time.sleep(5)
'''

'''
def forgotten_password():
    # open URL
    driver.get("https://www.facebook.com/login/")
    time.sleep(2)

    # Click on "Forgotten account?"
    driver.find_element(By.LINK_TEXT, "Forgotten account?").click()
    time.sleep(2)

    # ---- Title Verification ----
    expected_title = "Forgotten Password | Can't Log In | Facebook"
    actual_title = driver.title

    if actual_title == expected_title:
        print("Test Passed: Title matched")
    else:
        print("Test Failed: Title did not match")
        print("Expected:", expected_title)
        print("Actual  :", actual_title)

    # ---- Locate and enter email ----
    email_field = driver.find_element(By.XPATH, "(//input)[1]")
    email_field.send_keys("Shubhamtiwari@gmail.com")
    time.sleep(3)

    # ---- Locate and enter password (if field exists) ----
    # NOTE: Facebook password field does NOT appear on this page.
    # But adding code since you asked.
     
    password_field = driver.find_element(By.XPATH, "(//input)[2]")
    password_field.send_keys("password")
    time.sleep(3)

    email_field = driver.find_element(By.XPATH, "//input[@id='identify_email' and @name='email']")
    email_field.send_keys("Shubhamtiwari@gmail.com")
    time.sleep(3)

# Run the function
forgotten_password()
'''

def css_selector():
    driver.get("https://practice.expandtesting.com/login")
    print("Opened Login Page")
    time.sleep(1)

    # Enter username
    driver.find_element(By.CSS_SELECTOR, "#username").send_keys("practice")

    # Enter password
    driver.find_element(By.CSS_SELECTOR, "#password").send_keys("SuperSecretPassword!")

    # Find login button
    login_btn = driver.find_element(By.CSS_SELECTOR, ".btn.btn-bg.btn-primary.d-block.w-100")

    # Scroll to login button
    driver.execute_script("arguments[0].scrollIntoView(true);", login_btn)
    time.sleep(1)

    # Click login button
    login_btn.click()
    time.sleep(3)

# Call the function OUTSIDE the function
css_selector()

time.sleep(5)
driver.quit()