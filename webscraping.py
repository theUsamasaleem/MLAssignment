import requests
from bs4 import BeautifulSoup
import os
import pandas as pd

# Base URL
base_url = "https://www.bestpricepoolequipment.com.au/product-category/pool-equipment/"

# Folder for saving images
os.makedirs("pool-equipment", exist_ok=True)

# Function to scrape the website
def scrape_website(base_url):
    try:
        # Fetch the webpage
        print(f"Fetching the webpage: {base_url}")
        response = requests.get(base_url, timeout=10)
        response.raise_for_status()
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Scrape all product images
        print("Scraping images...")
        images = []
        for img_tag in soup.select(".product img"):  # Adjust the selector based on the structure
            img_url = img_tag.get("src")
            if img_url:
                img_url = img_url if img_url.startswith("http") else base_url + img_url
                images.append(img_url)
        
        # Download images
        for i, img_url in enumerate(images):
            try:
                print(f"Downloading image {i + 1}: {img_url}")
                img_data = requests.get(img_url, timeout=10).content
                with open(f"pool-equipment/image_{i + 1}.jpg", "wb") as img_file:
                    img_file.write(img_data)
            except requests.exceptions.RequestException as e:
                print(f"Error downloading {img_url}: {e}")
        
        print("Image scraping completed!")

        # Scrape product details
        print("Scraping product details...")
        products = []
        for product in soup.select(".product"):  # Adjust the selector based on the website's structure
            try:
                name = product.select_one(".woocommerce-loop-product__title").text.strip()
                price = product.select_one(".price").text.strip()
                link = product.select_one("a").get("href")  # Product link
                products.append({"Name": name, "Price": price, "Link": link})
            except AttributeError as e:
                print(f"Error scraping product details: {e}")
        
        # Save products to CSV
        if products:
            pd.DataFrame(products).to_csv("products.csv", index=False)
            print("Product details saved to 'products.csv'!")
        else:
            print("No products found.")

    except requests.exceptions.RequestException as e:
        print(f"Failed to fetch the webpage: {e}")

# Run the scraper
scrape_website(base_url)
