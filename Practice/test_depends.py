import time
import pytest


from selenium import webdriver
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions


options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)

@pytest.fixture(scope='module')
def setup():
    driver=webdriver.Chrome(options)
    driver.implicitly_wait(30)
    driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
    driver.maximize_window()
    time.sleep(2)
    yield driver
    driver.close()


@pytest.mark.dependency()               ## Independent testcase
def test_login(setup):
    driver = setup
    wait_obj = WebDriverWait(driver, 5)
    driver.find_element("name","username").send_keys("Admin")
    time.sleep(2)
    driver.find_element("name","password").send_keys("admin123456")
    time.sleep(2)
    driver.find_element("xpath","//button[contains(@type,'submit')]").click()
    time.sleep(2)
    print(driver.current_url)
    print(driver.title)
    # wait_obj.until(expected_conditions.url_contains('orangehrmlive'))
    wait_obj.until(expected_conditions.visibility_of_element_located(("xpath", "//h6[text()='Dashboard']")))

@pytest.mark.dependency(depends=['test_login'])  ## Dependent testcase
def test_logout(setup):
    driver = setup
    driver.find_element("css selector","i[class='oxd-icon bi-caret-down-fill oxd-userdropdown-icon']").click()
    time.sleep(2)
    driver.find_element("link text","Logout").click()

##############################################################################################################

# @pytest.mark.dependency()           ## Ind
# def test_login():
#     print("login executing")
#
#
# @pytest.mark.dependency(depends=['test_login'])         ## Dep
# def test_logout():
#     print("logout executing")
#
# ## collected 2 items
# ## test_depends.py::test_login     login executing         PASSED
# ## test_depends.py::test_logout    logout executing        PASSED
#
# '''
# If independent testcase is working fine, then dependent testcase also executes fine
# '''

#########################################################################################################

# @pytest.mark.dependency()           ## Ind
# def test_login():
#     raise Exception
#
# @pytest.mark.dependency(depends=['test_login'])         ## Dep
# def test_logout():
#     print("logout executing")

## collected 2 items
## test_depends.py::test_login     FAILED
## test_depends.py::test_logout    SKIPPED (test_logout depends on test_login)


#########################################################################################################

# @pytest.mark.dependency()           ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency()
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.dependency(depends=['test_login', 'test_signup'])         ## Dep
# def test_logout():
#     print("logout executing")

# ## collected 3 items
# ## test_depends.py::test_login     login executing         PASSED
# ## test_depends.py::test_signup    signup executing        PASSED
# ## test_depends.py::test_logout    logout executing        PASSED


#########################################################################################################

# @pytest.mark.dependency()           ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency()
# def test_signup():
#     raise Exception
#
# @pytest.mark.dependency(depends=['test_login', 'test_signup'])         ## Dep
# def test_logout():
#     print("logout executing")
#
# ## collected 3 items
# ## test_depends.py::test_login     login executing         PASSED
# ## test_depends.py::test_signup                            FAILED
# ## test_depends.py::test_logout                            SKIPPED (test_logout depends on test_signup)


'''
Incase of multiple independent testcases, if all the independent testcase executes without error then, dependent also works fine.
If any one of the independent testcase fails, then the dependent testcase will be skipped
'''

#########################################################################################################

# @pytest.mark.dependency()           ## Ind
# def test_login():
#     print("login executing")
#
# @pytest.mark.dependency(depends=['test_login'])
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.dependency(depends=['test_signup'])         ## Dep
# def test_logout():
#     print("logout executing")

## collected 3 items
## test_depends.py::test_login     login executing         PASSED
## test_depends.py::test_signup    signup executing        PASSED
## test_depends.py::test_logout    logout executing        PASSED

#########################################################################################################

# @pytest.mark.dependency()           ## Ind
# def test_login():
#     pr("login executing")
#
# @pytest.mark.dependency(depends=['test_login'])
# def test_signup():
#     print("signup executing")
#
# @pytest.mark.dependency(depends=['test_signup'])         ## Dep
# def test_logout():
#     print("logout executing")
#
# # collected 3 items
# # test_depends.py::test_login     FAILED
# # test_depends.py::test_signup    SKIPPED (test_signup depends on test_login)
# # test_depends.py::test_logout    SKIPPED (test_logout depends on test_signup)

#########################################################################################################

#########################################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()           ## Ind
#     def test_login(self):
#         print("login executing")
#
#     @pytest.mark.dependency(depends=['test_login'])         ## Dep
#     def test_logout(self):
#         print("logout executing")

# ## collected 2 items
# ## test_depends.py::TestSample::test_login     login executing         PASSED
# ## test_depends.py::TestSample::test_logout                            SKIPPED (test_logout depends on test_login)

'''
In the above example, pytest will look for test_login in the global area.
There is no independent testcase in the global area.
'''

#########################################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()           ## Ind
#     def test_login(self):
#         print("login executing")
#
#     @pytest.mark.dependency(depends=['TestSample::test_login'])         ## Dep
#     def test_logout(self):
#         print("logout executing")

## collected 2 items
## test_depends.py::TestSample::test_login     login executing         PASSED
## test_depends.py::TestSample::test_logout    logout executing        PASSED

#########################################################################################################

# class TestSample:
#
#     @pytest.mark.dependency()           ## Ind
#     def test_login(self):
#         pr("login executing")
#
#     @pytest.mark.dependency(depends=['TestSample::test_login'])         ## Dep
#     def test_logout(self):
#         print("logout executing")

# collected 2 items
# test_depends.py::TestSample::test_login FAILED
# test_depends.py::TestSample::test_logout SKIPPED (test_logout depends on TestSample::test_login)


