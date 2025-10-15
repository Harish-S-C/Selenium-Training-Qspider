import time
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://in.tradingview.com/")
# driver.maximize_window()
#
# driver.find_element("xpath","//span[text()='Search']").click()
# time.sleep(2)
# driver.find_element("xpath","//input[@name='query']").send_keys("NIFTY")
# time.sleep(2)
# driver.find_element("xpath","(//em[text()='NIFTY'])[4]").click()
# time.sleep(2)
# ele = driver.find_element("xpath","(//span[text()='NIFTY1!'])[2]/../../..//span[@data-qa-id='value']")
# print(ele.text)
#
# driver.close()
# import time

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(10)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element("name","username").send_keys("Admin")
# time.sleep(2)
# driver.find_element("name","password").send_keys("admin123")
# time.sleep(2)
# driver.find_element("xpath","//button[@type='submit']").click()
# time.sleep(1)
#
# elements = driver.find_elements("tag name","a")
# print(len(elements))
#
# for ele in elements:
#     print(ele.get_attribute('href'))
#
# driver.close()


# from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# wait_obj=WebDriverWait(driver,10)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("name","username").send_keys("Admin")
# time.sleep(2)
# driver.find_element("name","password").send_keys("admin123")
# time.sleep(2)
# wait_obj.until(expected_conditions.visibility_of_element_located(("xpath","//button[@type='submit']")))
# driver.find_element("xpath","//button[@type='submit']").click()
# time.sleep(1)
# print(driver.title)
# print(driver.current_url)
#
# driver.close()


# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://demo.automationtesting.in/Alerts.html")
# driver.maximize_window()
# time.sleep(2)

# driver.find_element("xpath","(//a[contains(text(),'Alert with OK')])[1]").click()
# time.sleep(2)
# driver.find_element("xpath","//button[contains(text(),'alert box')]").click()
# time.sleep(5)

# driver.find_element("xpath","//a[text()='Alert with Textbox ']").click()
# time.sleep(2)
# driver.find_element("xpath","//button[contains(text(),'prompt box')]").click()
# time.sleep(2)
# alert=driver.switch_to.alert
# alert.send_keys("This is Harish")
# alert.accept()
# time.sleep(5)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver=webdriver.Chrome(options)

# driver.get("https://admin:admin@the-internet.herokuapp.com/basic_auth")
# driver.maximize_window()
# time.sleep(2)

# driver.get("https://demo.automationtesting.in/FileUpload.html")
# driver.maximize_window()
# time.sleep(2)
#
# ele=driver.find_element("xpath","//input[@id='input-4']")
# file=r"D:\Python\selenium_training\Files\File2.txt"
#
# ele.send_keys(file)

# driver.get("https://testautomationpractice.blogspot.com/")
# time.sleep(2)
#
# multiple_file= driver.find_element("id","multipleFilesInput")
# file=r"D:\Python\selenium_training\Files\File2.txt"
# file2=r"D:\Python\selenium_training\Files\File3.txt"
#
# multiple_file.send_keys(f'{file}\n{file2}')
# time.sleep(2)


# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver=webdriver.Chrome(options)
#
# act_obj=ActionChains(driver)
#
# driver.implicitly_wait(30)
#
# wait_obj=WebDriverWait(driver,10)
#
# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# time.sleep(2)
#
# ele=driver.find_element("xpath","//a[@data-reactid='335']")
# print(ele.text)
#
# mouse_element=driver.find_element("xpath","(//a[text()='Home'])[1]")
# act_obj.move_to_element(mouse_element).perform()
# time.sleep(2)
# driver.find_element("xpath","//a[text()='Bath Robes']").click()
#
#
#
# # wait_obj.until(expected_conditions.visibility_of_element_located(("xpath","//h4[text()='Hooded Terry Cotton Bath Robe']")))
# wait_obj.until(expected_conditions.visibility_of_element_located(("xpath","//h4[text()='Hooded Terry Cotton Bath Robe']")))
# ele=driver.find_element("xpath","//h4[text()='Hooded Terry Cotton Bath Robe']")
# ele.click()
#
# handles=driver.window_handles
# print(len(handles))
# print(handles)
# time.sleep(2)
#
# driver.switch_to.window(handles[1])
# time.sleep(2)
#
# driver.find_element("xpath","//p[text()='4-5Y']").click()
# time.sleep(2)
# driver.find_element("xpath","//div[text()='ADD TO BAG']").click()
# time.sleep(2)
#
#
# driver.switch_to.window(handles[0])
# time.sleep(2)
# driver.refresh()
# time.sleep(1)
#
# cart=driver.find_element("xpath","//span[@data-reactid='1036']")
# print("Cart =",cart.text)
# time.sleep(2)
#
#
#
#
# driver.quit()

from selenium import webdriver
# from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.select import Select

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")
driver=webdriver.Chrome(options)

# wait_obj=WebDriverWait(driver,5)

driver.implicitly_wait(30)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

# dropdown_element=driver.find_element("id","country")
# select_obj=Select(dropdown_element)

# select_obj.select_by_index(2)
# select_obj.select_by_value('germany')

options=driver.find_elements("xpath","//select[@id='colors']/option")
print(len(options))


for opt in options:
    print(opt.text)
    if opt.text == "Green":
        opt.click()
        continue
time.sleep(10)

driver.quit()









































