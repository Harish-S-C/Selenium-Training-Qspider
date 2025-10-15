# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
#
# driver=webdriver.Chrome(options)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//button[text()='Simple Alert']").click()
# alert_obj=driver.switch_to.alert
# alert_obj.accept()
# alert_obj.dismiss()

#########################################################################################

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element("xpath","//button[text()='Confirmation Alert']").click()
# time.sleep(2)
# alert_obj=driver.switch_to.alert
# # alert_obj.accept()
# alert_obj.dismiss()

#########################################################################################
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element("xpath","//button[text()='Prompt Alert']").click()
# alert_obj=driver.switch_to.alert
# alert_obj.send_keys("Harish S Chikkammanavar")
# time.sleep(2)
# # alert_obj.accept()
# alert_obj.dismiss()

#########################################################################################
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(10)
#
# driver.get('https://admin:admin@the-internet.herokuapp.com/basic_auth')
# driver.maximize_window()
# # time.sleep(2)

#########################################################################################
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(10)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(1)
# choose_file = driver.find_element("id","singleFileInput")
# files=r"D:\Python\selenium_training\Files\File2.txt"
#
# choose_file.send_keys(files)

#########################################################################################
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(10)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
# choose_file = driver.find_element("xpath","//input[@id='singleFileInput']")
# file=r"C:\Users\haris\Downloads\HarishSCSoftwareEngineer.pdf"
# choose_file.send_keys(file)

#########################################################################################
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(30)
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
# multiple_files = driver.find_element("xpath","//input[@id='multipleFilesInput']")
# file4 = r"D:\Python\selenium_training\Files\HarishSCSoftwareEngineer.pdf"
# file2 = r"D:\Python\selenium_training\Files\File2.txt"
# file3 = r"D:\Python\selenium_training\Files\File3.txt"
#
# multiple_files.send_keys(f'{file4}\n{file3}\n{file2}')

#########################################################################################

# ## push notifications
#
from selenium import webdriver
import time
opts = webdriver.ChromeOptions()
opts.add_experimental_option("detach", True)
opts.add_argument('--disable-notifications')

driver = webdriver.Chrome(opts)

driver.get('https://whatmylocation.com/')
driver.maximize_window()
time.sleep(2)

