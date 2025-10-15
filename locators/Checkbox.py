from selenium import webdriver
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

# male_radio =driver.find_element("xpath","//input[@id='male']")
# print("Before Clicking",male_radio.is_selected())
# time.sleep(5)
# male_radio.click()
# print("After Clicking",male_radio.is_selected())

# wed_Checkbox=driver.find_element("id","wednesday")
# print("Before Clicking",wed_Checkbox.is_selected())
# time.sleep(5)
# wed_Checkbox.click()
# print("After Clicking",wed_Checkbox.is_selected())

mul_checkbox=driver.find_elements("xpath","//input[@type='checkbox' and contains(@id,'day')]")
print(len(mul_checkbox))
for all_checkbox in mul_checkbox:
    # all_checkbox.click()
    print(all_checkbox.get_attribute('id'))
    if all_checkbox=='saturday':
        all_checkbox.click()


