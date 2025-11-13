from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time
# setup driver
driver= webdriver.Chrome()

# open web page
driver.get('https://www.google.com/')
print("Page Title", driver.title)
# find search box
search_box = driver.find_element(By.NAME, 'q')
# type in query field
search_box.send_keys("Selenium Python")
search_box.send_keys(Keys.ENTER)
# wait for 3 sec
time.sleep(10)
print("Page Title", driver.title)
driver.close()