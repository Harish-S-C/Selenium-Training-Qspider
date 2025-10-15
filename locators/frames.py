# from selenium import webdriver
# import time
#
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver =  webdriver.Chrome(options)
#
# driver.get(r"D:\Python\selenium_training\Ramya_Class\iframe.html")
# driver.maximize_window()
# time.sleep(2)
#
# frame1 = driver.find_element("xpath","//iframe[@name='frame1']")
#
# driver.switch_to.frame(frame1)
# time.sleep(2)
# driver.find_element("name","q").send_keys("Iphone")
# time.sleep(5)
# driver.switch_to.parent_frame()
#
# frame2 = driver.find_element("xpath","//iframe[@name='frame2']")
#
# driver.switch_to.frame(frame2)
# time.sleep(2)
#
# driver.find_element("name","Search Support").send_keys("Checked in Frame")
# time.sleep(5)
#
# driver.switch_to.parent_frame()
# time.sleep(2)
#
# google = driver.find_element("xpath","//a[text()='Google']").click()
# driver.switch_to.parent_frame()
#
# driver.quit()

######################################################################################

# from selenium import webdriver
# import time
#
# options = webdriver.ChromeOptions()
# options.add_experimental_option("detach",True)
# driver = webdriver.Chrome(options)
#
# driver.get("https://demo.automationtesting.in/Frames.html")
# driver.maximize_window()
# time.sleep(2)
#
# frame = driver.find_element("name","SingleFrame")
#
# driver.switch_to.frame(frame)
# time.sleep(2)
#
# driver.find_element("xpath","//input[@type='text']").send_keys("Harish Chikkammanavar")
# time.sleep(2)
#
# driver.switch_to.parent_frame()
# time.sleep(5)
#
# driver.find_element("xpath","//a[text()='Iframe with in an Iframe']").click()
# time.sleep(2)
#
# outerframe = driver.find_element("xpath","//iframe[@src='MultipleFrames.html']")
# driver.switch_to.frame(outerframe)
# time.sleep(2)
#
# innerframe = driver.find_element("xpath","//iframe[@src='SingleFrame.html']")
# driver.switch_to.frame(innerframe)
#
# driver.find_element("xpath","//input[@type='text']").send_keys("Harish.Chikkammanavar")
# driver.switch_to.parent_frame()


#################################################################################################

from selenium import webdriver
from selenium .webdriver.common.action_chains import ActionChains
import time

options=webdriver.ChromeOptions()
options.add_experimental_option("detach",True)
driver=webdriver.Chrome(options)

act_obj = ActionChains(driver)

driver.get("https://www.linkedin.com/")
driver.maximize_window()
time.sleep(2)

google_frame = driver.find_element("xpath","//iframe[@title='Sign in with Google Button']")
time.sleep(2)

driver.switch_to.frame(google_frame)
time.sleep(2)

driver.find_element("xpath","//span[text()='Continue with Google']").click()
time.sleep(2)

driver.switch_to.parent_frame()

ele = driver.find_element("xpath","//h2[contains(text(),'chase my dream')]")
act_obj.scroll_to_element(ele).perform()

youtube_frame = driver.find_element("xpath","//iframe[@title='Gayatri Iyer: In it to chase my dream | #InItTogether']")
driver.switch_to.frame(youtube_frame)
time.sleep(2)

driver.find_element("xpath","//button[@title='Play']").click()
time.sleep(2)
driver.switch_to.parent_frame()









