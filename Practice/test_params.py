import pytest
from selenium import webdriver
import time


@pytest.fixture(scope='class', params=['chrome', 'firefox', 'edge'])
def launchbrowser(request):
    parameter = request.param

    if parameter == 'chrome':
        driver = webdriver.Chrome()
    elif parameter == 'firefox':
        driver = webdriver.Firefox()
    elif parameter == 'edge':
        driver = webdriver.Edge()
    driver.implicitly_wait(10)
    driver.get("https://demowebshop.tricentis.com/")
    driver.maximize_window()
    time.sleep(2)
    yield driver
    driver.close()

class TestRegister:
    def test_reglink(self,launchbrowser):
        launchbrowser.find_element("xpath","//a[text()='Register']").click()

    def test_radiobtn(self,launchbrowser):
        launchbrowser.find_element("id","gender-male").click()

    def test_Firstname(self,launchbrowser):
        launchbrowser.find_element("id","FirstName").send_keys("Harish")

    def test_Lastname(self,launchbrowser):
        launchbrowser.find_element("id","LastName").send_keys("Chikkammanavar")

    def test_Regemail(self,launchbrowser):
        launchbrowser.find_element("id","Email").send_keys("harishsc10@gmail.com")

    def test_RegPwd(self,launchbrowser):
        launchbrowser.find_element("id","Password").send_keys("Harish@123")

    def test_Cpwd(self,launchbrowser):
        launchbrowser.find_element("id","ConfirmPassword").send_keys("Harish@123")

class TestLogin:

    def test_Loginlink(self,launchbrowser):
        launchbrowser.find_element("xpath","//a[text()='Log in']").click()

    def test_LogEmail(self,launchbrowser):
        launchbrowser.find_element("id","Email").send_keys("harishsc10@gmail.com")

    def test_LogPwd(self,launchbrowser):
        launchbrowser.find_element("id","Password").send_keys("Harish@123")

