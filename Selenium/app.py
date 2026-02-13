from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select
import time

# Launch browser
driver = webdriver.Firefox()

# Open dropdown page
driver.get("https://the-internet.herokuapp.com/dropdown")

# Locate dropdown element
dropdown_element = driver.find_element(By.ID, "dropdown")

# Create Select object
dropdown = Select(dropdown_element)

# Ask user for input
user_choice = input("Choose option (1 or 2): ")

if user_choice == "1":
    dropdown.select_by_visible_text("Option 1")
elif user_choice == "2":
    dropdown.select_by_visible_text("Option 2")
else:
    print("Invalid choice")

# Wait 5 seconds so you can see selection
time.sleep(5)

# Close browser
driver.quit()
