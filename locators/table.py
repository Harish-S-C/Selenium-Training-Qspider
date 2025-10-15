#To find number of rows & Columns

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
#

# rows=len(driver.find_elements("xpath","//table[@name='BookTable']/tbody/tr"))
# time.sleep(1)
# columns=len(driver.find_elements("xpath","//table[@name='BookTable']/tbody/tr[1]/th"))
# print(rows)
# print(columns)
# driver.close()

#To Read Specific Row & Column data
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
# time.sleep(1)
# data=driver.find_element("xpath","//table[@name='BookTable']/tbody/tr[6]/td[3]")
# print(data.text)

# To Read all the rows & Column Data
from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

driver.implicitly_wait(30)

driver.get("https://testautomationpractice.blogspot.com/")
time.sleep(2)
for r in range(2,8):
    for c in range(1,5):
        data = driver.find_element("xpath", f"//table[@name='BookTable']/tbody/tr[{r}]/td[{c}]")
        # data = driver.find_element("xpath", "//table[@name='BookTable']/tbody/tr[" + str(r) + "]/td[" + str(c) + "]")
        print(data.text,end='\t\t')
    print()
driver.close()
