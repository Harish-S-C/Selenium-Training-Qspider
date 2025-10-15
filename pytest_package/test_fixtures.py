# def outer(func):
#     def wrapper(*args, **kwargs):
#         print("Good morning")
#         func(*args, **kwargs)
#     return wrapper
#
# @outer
# def login():
#     print("login executing")
#
# login()

#########################################################################################

import pytest

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 2 items
# ## test_fixtures.py::test_login    Good morning        login executing         PASSED
# ## test_fixtures.py::test_logout   Good morning        logout executing        PASSED

##########################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Good morning    login executing         PASSED
# ## test_fixtures.py::test_signup                   signup executing        PASSED
# ## test_fixtures.py::test_logout   Good morning    logout executing        PASSED

##########################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# def test_login(greet):
#     print("login executing")
#
# def test_signup(greet):
#     print("signup executing")
#
# def test_logout(greet):
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Good morning        login executing     PASSEDGood evening
# ## test_fixtures.py::test_signup   Good morning        signup executing    PASSEDGood evening
# ## test_fixtures.py::test_logout   Good morning        logout executing    PASSEDGood evening

'''
NOTE    :   The operations before yield will execute before the execution of the test function
            The operations after yield will execute after the execution of the test function
'''


##########################################################################################

# @pytest.fixture(autouse=True)
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# def test_login():
#     print("login executing")
#
# def test_signup():
#     print("signup executing")
#
# def test_logout():
#     print("logout executing")
#
# ## collected 3 items
# ## test_fixtures.py::test_login    Good morning        login executing         PASSEDGood evening
# ## test_fixtures.py::test_signup   Good morning        signup executing        PASSEDGood evening
# ## test_fixtures.py::test_logout   Good morning        logout executing        PASSEDGood evening

'''
NOTE    :   When we give autouse=True, the fixture will be applied for all the test_functions in that module by default.
'''

################################################################################

# @pytest.fixture()
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# class TestSample:
#
#     def test_login(self, greet):
#         print("login executing")
#
#     def test_signup(self, greet):
#         print("signup executing")
#
#     def test_logout(self, greet):
#         print("logout executing")
#
#
# ## collected 3 items
# ## test_fixtures.py::TestSample::test_login    Good morning        login executing     PASSEDGood evening
# ## test_fixtures.py::TestSample::test_signup   Good morning        signup executing    PASSEDGood evening
# ## test_fixtures.py::TestSample::test_logout   Good morning        logout executing    PASSEDGood evening

##########################################################################################


# @pytest.fixture(autouse=True)
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_logout(self):
#         print("logout executing")

# ## collected 3 items
# ## test_fixtures.py::TestSample::test_login    Good morning        login executing     PASSEDGood evening
# ## test_fixtures.py::TestSample::test_signup   Good morning        signup executing    PASSEDGood evening
# ## test_fixtures.py::TestSample::test_logout   Good morning        logout executing    PASSEDGood evening


##########################################################################################

# @pytest.fixture(scope='class')
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
#
# class TestSample:
#
#     def test_login(self, greet):
#         print("login executing")
#
#     def test_signup(self, greet):
#         print("signup executing")
#
#     def test_reg(self, greet):
#         print("reg executing")
#
#     def test_logout(self, greet):
#         print("logout executing")
#
# ## collected 4 items
# ## test_fixtures.py::TestSample::test_login    Good morning        login executing         PASSED
# ## test_fixtures.py::TestSample::test_signup                       signup executing        PASSED
# ## test_fixtures.py::TestSample::test_reg                          reg executing           PASSED
# ## test_fixtures.py::TestSample::test_logout                       logout executing        PASSEDGood evening

##########################################################################################

# @pytest.fixture(scope='class', autouse=True)
# def greet():
#     print("Good morning")           ## setup
#     yield
#     print("Good evening")           ## teardown
#
#
# class TestSample:
#
#     def test_login(self):
#         print("login executing")
#
#     def test_signup(self):
#         print("signup executing")
#
#     def test_reg(self):
#         print("reg executing")
#
#
# class TestExample:
#
#     def test_wishlist(self):
#         print("wishlist executing")
#
#     def test_cart(self):
#         print("cart executing")
#
#     def test_logout(self):
#         print("logout executing")

# ## collected 6 items
# ## test_fixtures.py::TestSample::test_login        Good morning        login executing     PASSED
# ## test_fixtures.py::TestSample::test_signup                           signup executing    PASSED
# ## test_fixtures.py::TestSample::test_reg                              reg executing       PASSEDGood evening
# ## test_fixtures.py::TestExample::test_wishlist    Good morning        wishlist executing  PASSED
# ## test_fixtures.py::TestExample::test_cart                            cart executing      PASSED
# ## test_fixtures.py::TestExample::test_logout                          logout executing    PASSEDGood evening

##########################################################################################

@pytest.fixture(scope='module', autouse=True)
def greet():
    print("Good morning")           ## setup
    yield
    print("Good evening")           ## teardown

def test_signup():
    print("signup executing")

def test_cart():
    print("cart executing")

class TestSample:

    def test_login(self):
        print("login executing")

    def test_reg(self):
        print("reg executing")

class TestExample:

    def test_wishlist(self):
        print("wishlist executing")


    def test_logout(self):
        print("logout executing")

# ## collected 6 items
# ## test_fixtures.py::test_signup               Good morning        signup executing        PASSED
# ## test_fixtures.py::test_cart                                     cart executing          PASSED
# ## test_fixtures.py::TestSample::test_login                        login executing         PASSED
# ## test_fixtures.py::TestSample::test_reg                          reg executing           PASSED
# ## test_fixtures.py::TestExample::test_wishlist                    wishlist executing      PASSED
# ## test_fixtures.py::TestExample::test_logout                      logout executing        PASSEDGood evening

############################################################################################################

