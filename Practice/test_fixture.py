import pygments
import pygments.filter
import pytest

# def test_login():
#     print("Login Executed")
# def test_logout():
#     print("Logout Executed")

#################################################################################
# @pytest.fixture()
# def greet():
#     print("Good Evening")
#
# def test_login(greet):
#     print("Login Executed")
#
# def test_logout(greet):
#     print("Logout Executed")

#################################################################################
# @pytest.fixture()
# def greet():
#     print("Good Evening")
#
# def test_signup():
#     print("Signup Executed")
#
# def test_login(greet):
#     print("Login Executed")
#
# def test_Logout(greet):
#     print("Logout Executed")

#################################################################################
# @pytest.fixture()
# def greet():
#     print("Good Evening")
#     yield
#     print("Good Night")
#
# def test_login(greet):
#     print("Login Executed")
#
# def test_logout():
#     print("Logout Executed")

#################################################################################
# @pytest.fixture(autouse=True)
# def greet():
#     print("Good Evening")
#     yield
#     print("Good Night")
#
# def test_signup():
#     print("Signup Executed")
#
# def test_login():
#     print("Login Executed")
#
# def test_logout():
#     print("Logout Executed")

#################################################################################
# @pytest.fixture
# def greet():
#     print("Good Evening")
#     yield
#     print("Good Night")
#
# class TestSample:
#     def test_login(self,greet):
#         print("Login Executed")
#
#     def test_logout(self,greet):
#         print("Logout Executed")

#################################################################################
# @pytest.fixture(autouse=True)
# def greet():
#     print("Good Evening")
#     yield
#     print("Good Night")
#
# def test_login():
#     print("Login Executed")
#
# def test_logout():
#     print("Logout Executed")

#################################################################################
# @pytest.fixture()
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
#
# class TestSample:
#     def test_login(self,greet):
#         print("Login Executed")
#
#     def test_signup(self,greet):
#         print("Sign Up Executed")
#
#     def test_logout(self):
#         print("Logout Executed")

# #######################################################################################
# @pytest.fixture(scope='class')
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
#
# class TestSample:
#     def test_login(self,greet):
#         print("Login Executed")
#
#     def test_signup(self,greet):
#         print("Sign Up Executed")
#
#     def test_register(self,greet):
#         print("Register Executed")
#
#     def test_logout(self,greet):
#         print("Logout Executed")


#######################################################################################
# @pytest.fixture(scope='class',autouse=True)
# def greet():
#     print("Good Morning")
#     yield
#     print("Good Evening")
#
#
# class TestSample:
#     def test_login(self):
#         print("Login Executed")
#
#     def test_signup(self):
#         print("Sign Up Executed")
#
#     def test_register(self):
#         print("Register Executed")
#
#     def test_logout(self):
#         print("Logout Executed")
#
# class TestExample:
#     def test_wishlist(self):
#         print("Wishlist Executed")
#
#     def test_cart(self):
#         print("Cart Executed")
#
#     def test_logout(self):
#         print("Logout Executed")


#######################################################################################
@pytest.fixture(scope='module',autouse=True)
def greet():
    print("Good Morning")
    yield
    print("Good Evening")

def test_checkin():
    print("Checed In")

def test_checkout():
    print("Checked Out")


class TestSample:
    def test_login(self):
        print("Login Executed")

    def test_signup(self):
        print("Sign Up Executed")

    def test_register(self):
        print("Register Executed")

    def test_logout(self):
        print("Logout Executed")

class TestExample:
    def test_wishlist(self):
        print("Wishlist Executed")

    def test_cart(self):
        print("Cart Executed")

    def test_logout(self):
        print("Logout Executed")

