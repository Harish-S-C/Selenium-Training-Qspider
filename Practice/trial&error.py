from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

anchor_tag=driver.find_elements("tag name","a")
print(len(anchor_tag))

# for i in anchor_tag:
#     print(i.text)

for i in anchor_tag:
    print(i.get_attribute('href'))

