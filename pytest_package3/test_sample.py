import pytest
import time

from selenium import webdriver

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")

@pytest.fixture(scope='class')
def launchbrowser():
    driver=webdriver.Chrome(options)
    driver.implicitly_wait(10)
    driver.get("https://www.saucedemo.com/")
    driver.maximize_window()
    time.sleep(2)
    yield driver
    driver.close()



class TestLogin:

    def test_enter_user_name(self,launchbrowser):
        launchbrowser.find_element("xpath","//input[@id='user-name']").send_keys("standard_user")

    def test_enter_password(self,launchbrowser):
        launchbrowser.find_element("xpath","//input[@id='password']").send_keys("secret_sauce")

    def test_login_btn(self,launchbrowser):
        launchbrowser.find_element("id","login-button").click()




