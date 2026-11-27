from selenium import webdriver

# driver=webdriver.Chrome()
# driver.get('https://www.google.com/')
# print(driver.title)
# driver.quit()

from selenium.webdriver.common.by import By

# driver=webdriver.Chrome()
# driver.get('https://www.google.com/')
# # heading=driver.find_elements(By.TAG_NAME,'div')
# # headings=driver.find_elements(By.TAG_NAME,'p')
# for heading in headings:
#  print(heading.text)
# driver.quit()

# driver=webdriver.Chrome()
# driver.get('https://www.w3schools.com/')
# products=driver.find_elements(By.CLASS_NAME,'dlh-title')
# for p in products:
#     print(p.text)
# driver.quit()

# driver=webdriver.Chrome()
# driver.get('https://www.w3schools.com/')
# button =driver.find_element(By.ID,'dashboard-hero')
# button.click()
# driver.quit()

# driver=webdriver.Chrome()
# driver.get('https://www.w3schools.com/')
# button =driver.find_elements(By.ID,'submit')
# for button in button:
#     button.click()
# driver.quit()

# driver=webdriver.Chrome()
# driver.get('https://www.google.com/')
# search_box=driver.find_element(By.NAME,'q')
# search_box.send_keys('Python any where')
# search_box.clear()
# driver.quit()


# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC

# driver=webdriver.Chrome()
# driver.get('https://www.w3schools.com/')
# wait=WebDriverWait(driver,10)
# heading=wait.until(
#     # EC.presence_of_element_located(
#     EC.presence_of_all_elements_located(
#         (By.TAG_NAME,'h1')
#     )
# )
# for x in heading:
#  print(x.text)
# driver.quit()