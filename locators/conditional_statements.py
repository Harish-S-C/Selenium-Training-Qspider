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
#
# web_element = driver.find_element("xpath","//h1[contains(text(),'Automation')]")
# print(web_element.is_displayed())
# time.sleep(5)
#
# driver.close()

###############################################################################

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://www.w3schools.com/tags/tryit.asp?filename=tryhtml_button_disabled")
# driver.maximize_window()
# time.sleep(2)
#
# frame1 = driver.find_element("xpath","//iframe[@id='iframeResult']")
# time.sleep(2)
#
# driver.switch_to.frame(frame1)
# time.sleep(2)
#
# ele = driver.find_element("xpath","//button[@type='button']")
# print(ele.is_displayed())
# print(ele.is_enabled())
# time.sleep(10)
# driver.close()

#######################################################################

from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

driver.get(r"D:\Python\selenium_training\Files\demo.html")
driver.maximize_window()
time.sleep(2)

disable = driver.find_element("xpath","(//button[@type='button'])[1]")
print("Button1 Is Disabled",disable.is_enabled())
enable = driver.find_element("xpath","(//button[@type='button'])[2]")
print("Button2 is Enabled",enable.is_enabled())

driver.close()


