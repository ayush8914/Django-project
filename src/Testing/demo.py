from selenium import webdriver  
from selenium.webdriver.common.by import By  
from selenium.webdriver.common.keys import Keys 
from selenium.webdriver.common.action_chains import ActionChains 
import time

driver = webdriver.Chrome()  

driver.get("http://127.0.0.1:8000/login")  
driver.fullscreen_window()

#login
driver.find_element(By.NAME,"username").send_keys("aaaaa") 
driver.fullscreen_window()
time.sleep(3) 
driver.find_element(By.NAME,"password").send_keys("qwer1234")  
time.sleep(3)
driver.find_element(By.ID,"login").send_keys(Keys.ENTER)  
driver.fullscreen_window()
time.sleep(1)

#search
time.sleep(2)
driver.find_element(By.ID,"search").send_keys("iphone14") 
time.sleep(4) 
driver.find_element(By.ID,"sbotton").send_keys(Keys.ENTER)  
driver.fullscreen_window()
time.sleep(5) 

driver.fullscreen_window()
driver.find_element(By.ID,"prolink").send_keys(Keys.ENTER) 

driver.fullscreen_window()
time.sleep(6) 
driver.fullscreen_window()
driver.find_element(By.ID,"allads").send_keys(Keys.ENTER)
time.sleep(4)

time.sleep(2)
driver.find_element(By.ID,"search").send_keys("oneplus8") 
time.sleep(4)
driver.find_element(By.ID,"sbotton").send_keys(Keys.ENTER)  
driver.fullscreen_window()
time.sleep(5) 

driver.fullscreen_window()
driver.find_element(By.ID,"prolink").send_keys(Keys.ENTER) 

driver.fullscreen_window()
time.sleep(6) 
driver.fullscreen_window()
driver.find_element(By.ID,"allads").send_keys(Keys.ENTER)
time.sleep(4)


#logout
driver.fullscreen_window()
driver.find_element(By.ID,"account").send_keys(Keys.ENTER) 
time.sleep(3)
time.sleep(2)

driver.fullscreen_window()
driver.find_element(By.ID,"search").send_keys("iphone14")  
driver.find_element(By.ID,"sbotton").send_keys(Keys.ENTER)  
driver.fullscreen_window()
time.sleep(5) 

driver.fullscreen_window()
driver.find_element(By.ID,"prolink").send_keys(Keys.ENTER) 
time.sleep(3)

driver.fullscreen_window()
driver.find_element(By.ID,"logout").send_keys(Keys.ENTER) 
driver.fullscreen_window()  
time.sleep(3)

driver.quit()