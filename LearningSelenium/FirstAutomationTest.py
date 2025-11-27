from selenium import webdriver

driver = webdriver.Firefox()

driver.get("https://ginimini.com/")
driver.maximize_window()
print(driver.title)
driver.close()
