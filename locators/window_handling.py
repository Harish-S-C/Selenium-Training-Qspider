# from selenium import webdriver
# import time
#
# options=webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver = webdriver.Chrome(options)
#
# driver.get("https://opensource-demo.orangehrmlive.com/web/index.php/auth/login")
# driver.maximize_window()
# time.sleep(2)
#
# driver.find_element("xpath","//a[text()='OrangeHRM, Inc']").click()
#
# handles = driver.window_handles
# print(handles)
#
# driver.switch_to.window(handles[1])
# time.sleep(2)
#
# driver.find_element("name","EmailHomePage").send_keys("harishhc@ttbsindia.com")
# time.sleep(2)
#
# driver.switch_to.window(handles[0])
# time.sleep(2)
#
# driver.find_element("xpath","//a[1]").click()
# time.sleep(2)
#
# handles2=driver.window_handles
# print(handles2)


# driver.quit()


#######################################################################################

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
# driver.find_element("xpath","//a[text()='Google+']").click()
# time.sleep(2)
#
# handles = driver.window_handles
# print(handles)
#
# driver.switch_to.window(handles[1])
# time.sleep(2)
#
# driver.find_element("id","header-mce-EMAIL").send_keys("harishsc10@gmail.com")
# time.sleep(7)
#
# driver.switch_to.window(handles[0])
# time.sleep(2)
#
# driver.find_element("xpath","//a[text()='YouTube']").click()
# time.sleep(2)
#
# handles2=driver.window_handles
# print(handles2)
#
# driver.switch_to.window(handles2[2])
# driver.find_element("name","search_query").send_keys("Iphone")
# time.sleep(10)
#
# driver.quit()

##########################################################################################
from selenium import webdriver
from selenium .webdriver.common.action_chains import ActionChains
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
options.add_argument("--disable-notifications")
driver=webdriver.Chrome(options)

act_obj = ActionChains(driver)

driver.get("https://myntra.com")
time.sleep(2)

ele = driver.find_element("xpath","(//a[text()='Home'])[1]")
act_obj.move_to_element(ele).perform()
time.sleep(2)

driver.find_element("xpath","//a[text()='Cups and Mugs']").click()
time.sleep(2)

driver.find_element("xpath","//h4[@class='product-product']").click()
time.sleep(2)

handles = driver.window_handles
print(handles)

driver.switch_to.window(handles[1])
time.sleep(2)

driver.find_element("xpath","//div[text()='ADD TO BAG']").click()
time.sleep(2)

driver.switch_to.window(handles[0])
time.sleep(2)

ele2 =driver.find_element("xpath","(//a[text()='Women'])[1]")
act_obj.move_to_element(ele2).perform()
time.sleep(2)

driver.find_element("xpath","//a[text()='Dresses']").click()
time.sleep(2)

driver.find_element("xpath","(//h4[@class='product-product'])[2]").click()
time.sleep(2)

handles2 = driver.window_handles
print(handles2)

driver.switch_to.window(handles2[2])
time.sleep(2)

driver.find_element("xpath","//div[@class='size-buttons-sku-price']").click()
time.sleep(2)

driver.find_element("xpath","//div[text()='ADD TO BAG']").click()
time.sleep(2)

bags= driver.find_element("xpath","//span[contains(@data-reactid,'1036')]")
print(bags.text)
print(bags.get_attribute('class'))

driver.quit()