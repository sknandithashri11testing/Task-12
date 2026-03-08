from selenium import webdriver
from selenium.webdriver.common.by import By

driver = webdriver.Chrome()
driver.get("https://www.guvi.in/")

# 1) Parent of 'Login'
parent = driver.find_element(By.XPATH, "//*[normalize-space(text())='Login']/parent::*")

# 2) First child of that parent
first_child = driver.find_element(By.XPATH, "(//*[normalize-space(text())='Login']/parent::*)/*[1]")

# 3) Second sibling
second_sibling = driver.find_element(By.XPATH, "//*[normalize-space(text())='Login']/following-sibling::*[2]")

# 4) Parent of element with href
href_parent = driver.find_element(By.XPATH, "//*[@href]/parent::*")

# 5a) All ancestors
ancestors = driver.find_elements(By.XPATH, "//*[normalize-space(text())='Login']/ancestor::*")

# 5b) Following siblings
following_sibs = driver.find_elements(By.XPATH, "//*[normalize-space(text())='Login']/following-sibling::*")

# 5c) All preceding elements
preceding = driver.find_elements(By.XPATH, "//*[normalize-space(text())='Login']/preceding::*")