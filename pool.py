from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.chrome.service import Service
from webdriver_manager.chrome import ChromeDriverManager
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time

# Initialize WebDriver
print("Initializing WebDriver...")
driver = webdriver.Chrome(service=Service(ChromeDriverManager().install()))

# Open the website
url = "https://www.bestpricepoolequipment.com.au/product-category/pool-equipment/"
print(f"Opening URL: {url}")
driver.get(url)

# Wait for the products to load
print("Waiting for products to load...")
WebDriverWait(driver, 10).until(
    EC.presence_of_all_elements_located((By.CLASS_NAME, 'product'))
)

# Ensure page is fully loaded
print("Page loaded successfully.")

# Find all product elements
print("Finding product elements...")
products = driver.find_elements(By.CLASS_NAME, 'product')
print(f"Found {len(products)} products.")

# Extract product details
product_data = []
for index, product in enumerate(products):
    try:
        print(f"Extracting data for product {index+1}...")
        title = product.find_element(By.CLASS_NAME, 'woocommerce-loop-product__title').text
        price = product.find_element(By.CLASS_NAME, 'price').text
        link = product.find_element(By.TAG_NAME, 'a').get_attribute('href')
        image_url = product.find_element(By.TAG_NAME, 'img').get_attribute('src')

        product_data.append({
            'title': title,
            'price': price,
            'link': link,
            'image_url': image_url,
        })
    except Exception as e:
        print(f"Error extracting data for product {index+1}: {e}")

# Print the scraped data
if product_data:
    print("Scraped product data:")
    for item in product_data:
        print(item)
else:
    print("No product data was scraped.")

# Close the browser
print("Closing the browser...")
driver.quit()
