# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(30)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
# rows=len(driver.find_elements("xpath","//table[@id='taskTable']//tr"))
# columns=len(driver.find_elements("xpath","//table[@id='taskTable']//tr[1]/th"))
# print(rows)
# print(columns)
# driver.close()

#To read a row & column specific Data
# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(30)
#
# driver.get("https://testautomationpractice.blogspot.com/")
# driver.maximize_window()
# time.sleep(2)
# data=driver.find_element("xpath","//table[@id='taskTable']//tbody/tr[4]/td[3]").text
# print(data)
# driver.close()

#To read all the data in a Table

from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

driver.implicitly_wait(30)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)
for r in range(2,6):
    for c in range(1,6):
        # data=driver.find_element("xpath",f"//table[@id='taskTable']//tbody/tr[{r}]/td[{c}]")
        data = driver.find_element("xpath", "//table[@id='taskTable']//tbody/tr[" + str(r) + "]/td[" + str(c) + "]")
        print(data.text,end="  ")
    print()
driver.close()