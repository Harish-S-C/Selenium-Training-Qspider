from selenium import webdriver
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver = webdriver.Chrome(options)

driver.get("https://demowebshop.tricentis.com/")
driver.maximize_window()
time.sleep(2)

class TestRegister:

    def test_reg_link(self):
        driver.find_element("xpath","//a[text()='Register']").click()

    def test_gender_male(self):
        driver.find_element("id","gender-male").click()

    def test_first_name(self):
        driver.find_element("id","FirstName").send_keys("Harish")

    def test_last_name(self):
        driver.find_element("id","LastName").send_keys("Chikkammanavar")

    def test_email(self):
        driver.find_element("id","Email").send_keys("harishsc10@gmail.com")

    def test_password(self):
        driver.find_element("id","Password").send_keys("Harish@123")

    def test_confirm_password(self):
        driver.find_element("id","ConfirmPassword").send_keys("Harish@123")

class TestLogin:

    def test_loginlink(self):
        driver.find_element("xpath","//a[text()='Log in']").click()

    def test_email(self):
        driver.find_element("id","Email").send_keys("harishsc10@gmail.com")

    def test_Pass(self):
        driver.find_element("id","Password").send_keys("Harish@123")