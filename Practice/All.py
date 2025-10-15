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
# print(driver.name)
# print(driver.current_url)
# print(driver.title)

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//a[text()='OrangeHRM, Inc']").click()
# time.sleep(10)
#
# driver.quit()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://www.google.com/")
# driver.maximize_window()
# time.sleep(5)
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# time.sleep(10)
# driver.back()
# time.sleep(5)
# driver.refresh()
# time.sleep(10)
# driver.forward()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("id","rcmloginuser").send_keys("Harish")
# time.sleep(10)
# driver.find_element("id","rcmloginpwd").send_keys("123456")
# time.sleep(5)

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(10)
# driver.find_element("name","_user").send_keys("Harish")
# time.sleep(2)
# driver.find_element("name","_pass").send_keys("123456789")
# time.sleep(10)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("link text","OrangeHRM, Inc").click()
# time.sleep(10)
# driver.quit()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("partial link text","OrangeHRM").click()
# time.sleep(10)
# driver.quit()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("class name","oxd-input.oxd-input--active").send_keys("Harish")
# time.sleep(10)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# anchor_tag = driver.find_element("tag name","a").click()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("css selector","input[class='oxd-input oxd-input--active']").send_keys("Harish")


# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(2)
# driver.find_element("css selector","input[placeholder='Username']").send_keys("Harish S C")
# time.sleep(2)
# driver.find_element("css selector","input[placeholder='Password']").send_keys("123456789")
# time.sleep(7)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","(/html/body/div[1]/div/section/div/div/form/table/tbody/tr/td[2]/input)[1]").send_keys("Basava Urs")
# time.sleep(3)
# driver.find_element("xpath","(/html/body/div[1]/div/section/div/div/form/table/tbody/tr/td[2]/input)[2]").send_keys("Chethan Urs")
# time.sleep(10)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//input[@name='username']").send_keys("admin")
# time.sleep(2)
# driver.find_element("xpath","//input[@name='password']").send_keys("admin123")
# time.sleep(2)
# driver.find_element("xpath","//button[@type='submit']").click()
# time.sleep(10)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//a[text()='OrangeHRM, Inc']").click()
# time.sleep(5)
# driver.quit()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","(//input[@class='form-control'])[6]").send_keys("Harish S C")
# time.sleep(2)
# driver.find_element("xpath","(//input[@class='form-control'])[7]").send_keys("Harish123456789")
# time.sleep(10)
#
# driver.close()


# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(2)
#
# ele=driver.find_element("xpath","//input[contains(@name,'_user')]")
# ele.send_keys("Harish")

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://mail.hostinger.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//input[starts-with(@name,'_user')]").send_keys("harishsc10@gmail.com")

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://in.tradingview.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","(//button[@aria-label='Search'])[1]").click()
# time.sleep(2)
# driver.find_element("xpath","//input[@name='query']").send_keys("Gold")
# time.sleep(2)
# driver.find_element("xpath","(//em[text()='Gold'])[2]").click()
# time.sleep(2)
# ele = driver.find_element("xpath","//span[text()='GOLD']/../../..//span[@class='highlight-maJ2WnzA highlight-BSF4XTsE price-qWcO4bp9']")
# print(ele.text)


# from selenium import webdriver
# import time
#
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get(r"D:\Python\selenium_training\Files\demo.html")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//table[@name='selenium']/tbody/tr/td[text()='Java']/..//input[@type='checkbox']").click()
# time.sleep(2)
# driver.find_element("xpath","//table[@name='selenium']//tr/td[text()='Python']/..//input[@type='checkbox']").click()
# time.sleep(10)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get(r"D:\Python\selenium_training\Files\demo.html")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//td[text()='Android']/..//a[text()='Download']").click()
# time.sleep(15)
# driver.quit()

# from selenium  import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://www.makemytrip.com/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//span[@class='commonModal__close']").click()
# time.sleep(2)
# driver.find_element("xpath","//span[text()='Departure']").click()
# time.sleep(10)
# def select(mon,date):
#     while True:
#         try:
#             driver.find_element("xpath",f"//div[text()='{mon}']/../..//p[text()={date}]").click()
#             break
#         except:
#             driver.find_element("xpath","//span[@aria-label='Next Month']").click()
#
# select("June 2026",20)

'''
1.  wap to print the elements present at the footer of https://demowebshop.tricentis.com/
2.  wap to print the elements present in the categories section in https://demowebshop.tricentis.com/
3.  wap to print all the elements present in the popular searches in https://www.myntra.com/
4.  wap to print all the links present in https://www.python.org/
all links --> href attribute --> anchor tags
5.  wap to write the data to the textboxes present in demo.html
'''

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
#
# footer_element = driver.find_elements("xpath","//div[@class='footer']//a")
# print(len(footer_element))
# for footer in footer_element:
#     print(footer.text)
#
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://demowebshop.tricentis.com/")
# driver.maximize_window()
# time.sleep(2)
# categories_list = driver.find_elements("xpath","//div[@class='block block-category-navigation']//a")
# print(len(categories_list))
# for categoreies in categories_list:
#     print(categoreies.text)
# time.sleep(2)
# driver.close()

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.get("https://www.python.org/")
# driver.maximize_window()
# time.sleep(2)
#
# all_elements = driver.find_elements("tag name","a")
# print(len(all_elements))
#
# # for element in all_elements:
# #     print(element.text)
#
# for element in all_elements:
#     print(element.get_attribute("href"))

# driver.close()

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
#
# rows = driver.find_elements("xpath","//table[@name='BookTable']//tr")
# time.sleep(1)
# columns =driver.find_elements("xpath","//table[@name='BookTable']//tr/th")
# time.sleep(1)
# print(len(rows))
# print(len(columns))


# ele = driver.find_element("xpath","//table[@name='BookTable']//tr[5]/td[3]")
# print(ele.text)
# for r in range(2,8):
#     for c in range(1,5):
#         ele = driver.find_element("xpath",f"//table[@name='BookTable']//tr[{r}]/td[{c}]")
#         print(ele.text,end="    ")
#     print()
#
# driver.close()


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

# driver.find_element("id","alertBtn").click()
# alert = driver.switch_to.alert
# time.sleep(5)
# alert.accept()
# alert.dismiss()

# driver.find_element("id","confirmBtn").click()
# time.sleep(5)
# alert=driver.switch_to.alert
# # alert.accept()
# alert.dismiss()


# driver.find_element("id","promptBtn").click()
# alert=driver.switch_to.alert
# alert.send_keys("Harish Chikkammanavar")
# alert.accept()



# from selenium import webdriver
# from selenium.webdriver.common.action_chains import ActionChains
# from selenium .webdriver.common.keys import Keys
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable_notifications")
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(30)
#
# act_obj = ActionChains(driver)
#
# driver.get("https://www.myntra.com/")
# driver.maximize_window()
# time.sleep(2)
# #Mouse Hover
# ele = driver.find_element("xpath","(//a[text()='Men'])[1]")
# act_obj.move_to_element(ele).perform()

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
# # current_file = driver.find_element("id","singleFileInput")
# # file_path =r"D:\Python\selenium_training\Files\File3.txt"
# #
# # current_file.send_keys(file_path)
#
# multiple_file= driver.find_element("id","multipleFilesInput")
# file1 =r"D:\Python\selenium_training\Files\HarishSCSoftwareEngineer.pdf"
# file2= r"D:\Python\selenium_training\Files\File3.txt"
#
# multiple_file.send_keys(f'{file1}\n{file2}')



# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# options.add_argument("--disable-notifications")
# driver=webdriver.Chrome(options)
#
# driver.get('https://www.irctc.co.in/nget/train-search')
# time.sleep(2)
#
# driver.find_element("xpath","//button[text()='OK']").click()
# time.sleep(2)
#
# driver.find_element('xpath', '(//div[@role="button"])[1]').click()
# time.sleep(2)
#
# driver.find_element('xpath', '//span[text()="AC 3 Tier (3A)"]').click()
# time.sleep(2)
#
# driver.find_element('xpath', '(//div[@role="button"])[2]').click()
# time.sleep(2)
#
# driver.find_element('xpath', '//span[text()="PREMIUM TATKAL"]').click()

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

import time

from selenium import webdriver

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")
driver=webdriver.Chrome(options)


driver.get("https://www.saucedemo.com/")
driver.maximize_window()
time.sleep(2)

driver.find_element("id","user-name").send_keys("standard_user")
driver.find_element("id","password").send_keys("secret_sauce")
driver.find_element("id","login-button").click()





