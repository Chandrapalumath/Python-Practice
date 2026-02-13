# from selenium import webdriver
# from selenium.webdriver.common.by import By
# from selenium.webdriver.support.ui import WebDriverWait
# from selenium.webdriver.support import expected_conditions as EC
# import time

# # Launch browser
# # driver = webdriver.Firefox()
# driver = webdriver.Remote(
#    command_executor='https://the-internet.herokuapp.com',
#    options=webdriver.ChromeOptions()
# )
# # Open homepage
# driver.get("https://the-internet.herokuapp.com")

# # Wait object
# wait = WebDriverWait(driver, 10)

# # Click Form Authentication link
# login_link = wait.until(
#     EC.element_to_be_clickable((By.LINK_TEXT, "Form Authentication"))
# )
# login_link.click()

# # Wait until username field appears
# wait.until(
#     EC.presence_of_element_located((By.ID, "username"))
# )

# # Enter username
# driver.find_element(By.ID, "username").send_keys("tomsmith")

# # Enter password
# driver.find_element(By.ID, "password").send_keys("SuperSecretPassword!")

# # Click login button
# driver.find_element(By.CSS_SELECTOR, "button[type='submit']").click()

# # Verify success message
# success_message = wait.until(
#     EC.presence_of_element_located((By.ID, "flash"))
# )

# print("Login Message:", success_message.text)

# # Stay on page for 10 seconds
# time.sleep(10)

# # Close browser
# driver.quit()

from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options

options = Options()
options.add_argument("--start-maximized")

driver = webdriver.Chrome(options=options)
driver.get("https://the-internet.herokuapp.com")

print(driver.title)
driver.quit()