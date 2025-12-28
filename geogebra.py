from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from selenium.webdriver.chrome.options import Options
from bs4 import BeautifulSoup
import time

# Setup Selenium WebDriver
chrome_options = Options()
chrome_options.add_argument("--headless")  # Run in headless mode (no GUI)
driver_service = Service("path_to_your_chromedriver")  # Specify your path to ChromeDriver
driver = webdriver.Chrome(service=driver_service, options=chrome_options)

# URL of the GeoGebra page to scrape
url = "https://www.geogebra.org/m/x5dghz3f"  # Replace this with the actual URL
driver.get(url)

# Wait for the page to load and JavaScript to finish
time.sleep(5)  # Adjust this delay if needed, based on how long the page takes to load

# Scrape the page source
soup = BeautifulSoup(driver.page_source, "html.parser")

# Example of how you can extract the equations - this depends on the structure of the page
# Look for specific elements like equation containers or script tags
equations = soup.find_all("script", {"type": "application/json"})  # Modify as needed

# Print out the equations or their content
for equation in equations:
    print(equation.text)

# Close the browser
driver.quit()
