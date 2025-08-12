from selenium import webdriver
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
import time

def open_browser():
    options = webdriver.ChromeOptions()
    
    # # ✅ Add this to run in headless mode (optional)
    options.add_argument("--incognito")
    options.add_argument("--window-size=1920,1080")  # ✅ Ensure a virtual screen size

    # Use webdriver_manager to automatically handle ChromeDriver
    driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()), options=options)
    time.sleep(3)  # Give it time to fully load
    driver.set_page_load_timeout(60)  # Timeout after 60 seconds
    print("✅ Browser opened successfully.")
    return driver

