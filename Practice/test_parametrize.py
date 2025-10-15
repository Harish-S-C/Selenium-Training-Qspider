import pytest
import time

# @pytest.mark.parametrize("a, b",[(10,20)])
# def test_add(a,b):
#     print(a + b)

# @pytest.mark.parametrize("a, b",[(10,20),(-1,3),(5,-8),(100,200)])
# def test_add(a,b):
#     print(a + b)


from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions

opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)

driver = webdriver.Chrome(opts)
wait_obj = WebDriverWait(driver, 5)

@pytest.mark.parametrize('username, password', [('standard_user', 'secret_sauce'), ('abcd', '12345667899'), ('standard', 'secret')])
def test_login(username, password):
    driver.get('https://www.saucedemo.com/')
    time.sleep(2)
    driver.find_element('xpath', '//input[@id="user-name"]').send_keys(username)
    time.sleep(1)
    driver.find_element('xpath', '//input[@id="password"]').send_keys(password)
    time.sleep(1)
    driver.find_element('xpath', '//input[@id="login-button"]').click()
    time.sleep(3)

    try:
        wait_obj.until(expected_conditions.url_contains('inventory'))
        print("Valid credentials, Successfull login")
    except:
        print("Invalid credentials, Unsucessfull login")

