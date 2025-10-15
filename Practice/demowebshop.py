from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")
driver=webdriver.Chrome(options)

driver.implicitly_wait(10)

driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
time.sleep(2)

driver.find_element("xpath","//a[text()='Register']").click()
driver.find_element("id","gender-male").click()
driver.find_element("id","FirstName").send_keys("Harish")
driver.find_element("id","LastName").send_keys("Chikkammanavar")
driver.find_element("id","Email").send_keys("harishsc10@gmail.com")
driver.find_element("id","Password").send_keys("Harish@123")
driver.find_element("id","ConfirmPassword").send_keys("Harish@123")

driver.find_element("xpath","//a[text()='Log in']").click()
driver.find_element("id","Email").send_keys("harishsc10@gmail.com")
driver.find_element("id","Password").send_keys("Harish@123")

