# from selenium import webdriver
# from selenium.webdriver.support.select import Select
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
# listbox = driver.find_element("xpath","//select[@id='standard_cars']")
# select_obj = Select(listbox)

# select_obj.select_by_index(1)
# time.sleep(2)
# select_obj.select_by_index(4)
# time.sleep(2)
# select_obj.select_by_index(8)
# time.sleep(2)

# select_obj.select_by_value("bmw")
# time.sleep(2)
# select_obj.select_by_value("lr")
# time.sleep(2)
# select_obj.select_by_value("nin")
# time.sleep(2)

# select_obj.select_by_visible_text('Ford')
# time.sleep(2)
# select_obj.select_by_visible_text('Mercedes')
# time.sleep(2)
# select_obj.select_by_visible_text('Volvo')

################################################################################


# from selenium import webdriver
# from selenium.webdriver.support.select import Select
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
# multilistbox = driver.find_element("xpath","//select[@id='multiple_cars']")
# select_obj =Select(multilistbox)

# select_obj.select_by_index(4)
# time.sleep(3)
# select_obj.select_by_index(8)
# time.sleep(2)
# select_obj.select_by_index(2)
# time.sleep(2)

# select_obj.select_by_value("bmw")
# time.sleep(2)
# select_obj.select_by_value("lr")
# time.sleep(2)
# select_obj.select_by_value("nin")
# time.sleep(2)

# select_obj.select_by_visible_text('Ford')
# time.sleep(2)
# select_obj.select_by_visible_text('Mercedes')
# time.sleep(2)
# select_obj.select_by_visible_text('Volvo')

###############################################################################

# from selenium import webdriver
# from selenium.webdriver.support.select import Select
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver = webdriver.Chrome(options)
#
# driver.get('https://testautomationpractice.blogspot.com/')
# driver.maximize_window()
# time.sleep(2)

# listbox = driver.find_element("xpath","//select[@id='country']")
# select_obj=Select(listbox)

#Single Select of List Box

# #select by index(index num)
# select_obj.select_by_index(2) #United Kingdom
# time.sleep(2)
# select_obj.select_by_index(5) #Australia
# time.sleep(2)
# select_obj.select_by_index(9) #India

##Select_by_value('value')
# select_obj.select_by_value('germany')
# time.sleep(2)
# select_obj.select_by_value('japan')
# time.sleep(2)
# select_obj.select_by_value('china')
# time.sleep(2)

#WSelect_by_visible_text('text')
# select_obj.select_by_visible_text('Brazil')
# time.sleep(2)
# select_obj.select_by_visible_text('France')
# time.sleep(2)
# select_obj.select_by_visible_text('India')
# time.sleep(2)

## Multiple Select of list box

# multiselectbox = driver.find_element("xpath","//select[@id='colors']")
# select_obj=Select(multiselectbox)
# #select_by_index(index num)
# select_obj.select_by_index(0) #Red
# time.sleep(2)
# select_obj.select_by_index(2) #Green
# time.sleep(2)
# select_obj.select_by_index(3) #Yellow
# time.sleep(5)
#
# select_obj.deselect_all()

########################################################################################
# Non Standard

# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
#
# options.add_argument("--disable-notifications")
# driver=webdriver.Chrome(options)
#
# driver.implicitly_wait(30)
#
# driver.get("https://www.irctc.co.in/nget/train-search")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//button[text()='OK']").click()
#
# driver.find_element("xpath","(//div[@role='button'])[2]").click()
# time.sleep(2)
#
# driver.find_element("xpath","//span[text()='LOWER BERTH/SR.CITIZEN']").click()
# time.sleep(2)

########################################################################################

# from selenium import webdriver
# import time
#
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver = webdriver.Chrome(options)
#
# driver.get("https://www.dummyticket.com/dummy-ticket-for-visa-application/")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","(//b[@role='presentation'])[7]").click()
# time.sleep(7)
#
# # driver.find_element("xpath","//li[text()='Israel']").click()
# # time.sleep(2)
#
# driver.find_element("xpath","//li[text()='Ireland']").click()
# time.sleep(2)
#
# driver.close()

########################################################################################

# from selenium import webdriver
# from selenium.webdriver.support.select import Select
# import  time
#
# opts = webdriver.ChromeOptions()
# opts.add_experimental_option("detach", True)
#
# driver = webdriver.Chrome(opts)
#
# driver.get(r'D:\Python\selenium_training\Files\demo.html')
# time.sleep(2)
#
# listbox = driver.find_element('xpath', '//select[@id="standard_cars"]')
# select_obj = Select(listbox)
#
# all_cars = driver.find_elements('xpath', '//select[@id="standard_cars"]/option')
# print(len(all_cars))             ## list of web-elements         ## [wb1, wb2, wb3, wb4,...wb12]

# ## select_by_index
# for i in range(0, len(all_cars)):
#     select_obj.select_by_index(i)
#     time.sleep(0.5)
#
# ## select_by_value
# for car in all_cars:
#     value = car.get_attribute('value')
#     select_obj.select_by_value(value)
#     time.sleep(0.75)
#
# # select_by_visible_text
# for car in all_cars:
#     ele_text = car.text
#     select_obj.select_by_visible_text(ele_text)
#     time.sleep(0.5)


from selenium import webdriver
import time

options = webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver = webdriver.Chrome(options)

driver.get("https://testautomationpractice.blogspot.com/")
driver.maximize_window()
time.sleep(2)

all_dropdown = driver.find_elements("xpath","//select[@id='country']/option")
print(len(all_dropdown))

for all in all_dropdown:
    print(all.text)
    # print(all.get_attribute('value'))

    if all.text=="Brazil":
        all.click()



# driver.close()









