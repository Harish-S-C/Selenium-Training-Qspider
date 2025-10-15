from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

driver.implicitly_wait(30)

driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
driver.maximize_window()
time.sleep(2)

driver.find_element("name","username").send_keys("Admin")
time.sleep(2)
driver.find_element("name","password").send_keys("admin123")
time.sleep(2)
driver.find_element("xpath","//button[contains(@type,'submit')]").click()
time.sleep(2)
print(driver.current_url)
print(driver.title)
driver.find_element("css selector","i[class='oxd-icon bi-caret-down-fill oxd-userdropdown-icon']").click()
time.sleep(10)
driver.find_element("link text","Logout").click()