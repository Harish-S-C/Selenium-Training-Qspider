from selenium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.keys import Keys
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notification")
driver=webdriver.Chrome(options)

ac_obj=ActionChains(driver)

driver.implicitly_wait(30)

##Mouse Hover

# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# time.sleep(2)


# men = driver.find_element("xpath","(//a[text()='Men'])[1]")
# ac_obj.move_to_element(men).perform()
# time.sleep(2)
# home = driver.find_element("xpath","(//a[text()='Home'])[1]")
# ac_obj.move_to_element(home).perform()
# time.sleep(2)
# studio =driver.find_element("xpath","//a[text()='Studio']")
# ac_obj.move_to_element(studio).perform()

#################################################################################
#Right Click

# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
#
# # ac_obj.context_click().perform()
# # time.sleep(2)
#
# ele = driver.find_element("xpath","//h2[text()='Tabs']")
# ac_obj.context_click(ele).perform()
# time.sleep(2)

# driver.get("https://swisnl.github.io/jQuery-contextMenu/demo.html")
# driver.maximize_window()
# time.sleep(2)
# ele = driver.find_element("xpath","//span[text()='right click me']")
# ac_obj.context_click(ele).perform()

##############################################################################################
#double click

# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()
# time.sleep(2)
#
# ele = driver.find_element("xpath","//button[text()='Copy Text']")
# ac_obj.double_click(ele).perform()

##############################################################################################
# drag and drop

# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()
# time.sleep(2)
#
# drag_element = driver.find_element("xpath","//p[text()='Drag me to my target']")
# drop_element = driver.find_element("xpath","//p[text()='Drop here']")
#
# ac_obj.drag_and_drop(drag_element,drop_element).perform()

#########################################################################################################

'''Scrolling operations'''

'''
scroll till a specific web-element
'''
# driver.get('https://www.myntra.com/')
# driver.maximize_window()
# time.sleep(2)
#
# ele = driver.find_element('xpath', "//div[text()=' POPULAR SEARCHES ']")
# ac_obj.scroll_to_element(ele).perform()

##-------------------------------------------------------------------------------------
'''
pagedown-pageup scrolling
'''

# driver.get('https://www.myntra.com/')
# driver.maximize_window()
# time.sleep(2)
#
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_DOWN).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_UP).perform()
# time.sleep(1)
# ac_obj.send_keys(Keys.PAGE_UP).perform()

# ##-------------------------------------------------------------------------------------
'''
Scroll down till the end of the application and go back to the start
'''
# driver.get('https://www.myntra.com/')
# time.sleep(2)
#
# ac_obj.send_keys(Keys.END).perform()
# time.sleep(2)
#
# ac_obj.send_keys(Keys.HOME).perform()

#########################################################################################
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@name="firstname"]').send_keys('Harry')
# time.sleep(1)

# ac_obj.send_keys(Keys.TAB).perform()        ## The control will shift to the lastname
# time.sleep(1)
# ac_obj.send_keys('Potter').perform()
# time.sleep(2)

# ac_obj.send_keys(Keys.BACKSPACE).perform()
# time.sleep(2)
# ac_obj.send_keys(Keys.BACKSPACE).perform()

#########################################################################################
# driver.get('https://www.facebook.com/r.php?entry_point=login')
# time.sleep(2)
#
# fname = driver.find_element('xpath', '//input[@name="firstname"]')
# lname = driver.find_element('xpath', '//input[@name="lastname"]')
#
# fname.send_keys('Harry')
# time.sleep(2)
#
# fname.send_keys(Keys.CONTROL + 'a')         ## select the data
# fname.send_keys(Keys.CONTROL + 'c')         ## copy the data
# #
# ac_obj.send_keys(Keys.TAB).perform()        ## switching the control to last name
# time.sleep(2)
# lname.send_keys(Keys.CONTROL + 'v')         ## paste the data


################################################################################################
## ctrl + a
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# ac_obj.key_down(Keys.CONTROL).send_keys('A').key_up(Keys.CONTROL).perform()

# ############################################################################################################

## ctrl + backspace
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="name"]').send_keys('Harry Potter')
# time.sleep(2)
# ac_obj.key_down(Keys.CONTROL).send_keys(Keys.BACKSPACE).key_up(Keys.CONTROL).perform()

# ##-------------------------------------------------------------------

## shift
# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
# driver.find_element('xpath', '//input[@id="name"]').send_keys('harry')
# time.sleep(2)
# ac_obj.key_down(Keys.SHIFT).send_keys('a').perform()

# ##-------------------------------------------------------------------

# driver.get('https://testautomationpractice.blogspot.com/')
# time.sleep(2)
#
# driver.find_element('xpath', '//input[@id="name"]').send_keys('Harry Potter')
# time.sleep(2)
# ac_obj.send_keys(Keys.TAB).perform()
# time.sleep(2)
# ac_obj.send_keys('harry@gmail.com').perform()

