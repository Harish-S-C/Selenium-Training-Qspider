import pytest
from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")

# @pytest.fixture(scope='class')
# def launchbrowser():
#     driver=webdriver.Chrome(options)
#     driver.implicitly_wait(10)
#     driver.get("https://demowebshop.tricentis.com/")
#     driver.maximize_window()
#     time.sleep(2)
#     yield driver
#     driver.close()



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


