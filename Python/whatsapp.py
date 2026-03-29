

from selenium import webdriver
from selenium.webdriver.support.ui import WebDriberWait

from selenium.webdriver.support import experted_conditions as EC
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time

# Launch browser
driver = webdriver.Chrome()
driver.get("https://web.whatsapp.com")

# Wait for QR scan
print("Scan the QR code to log in...")
time.sleep(20)  # Adjust as needed

# Search for contact
contact_name = "Friend Name"
search_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="3"]')
search_box.click()
search_box.send_keys(contact_name)
time.sleep(2)
search_box.send_keys(Keys.ENTER)

# Send message
message_box = driver.find_element(By.XPATH, '//div[@contenteditable="true"][@data-tab="10"]')
message_box.click()
message_box.send_keys("Hello from Selenium!")
message_box.send_keys(Keys.ENTER)

# Optional: close browser
# driver.quit()