import requests
from bs4 import BeautifulSoup
import pandas as pd
from datetime import datetime

url = "https://www.amazon.in/s?k=laptop"

headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/137.0.0.0 Safari/537.36",
    "Accept-Language": "en-US,en;q=0.9"
}

response = requests.get(url, headers=headers)

print("Status Code:", response.status_code)

if response.status_code != 200:
    print("Failed to fetch page")
    exit()

soup = BeautifulSoup(response.text, "html.parser")

items = soup.find_all("div", {"data-component-type": "s-search-result"})

products = []

for item in items:

    # Title
    title_tag = item.find("h2")
    title = title_tag.get_text(strip=True) if title_tag else "N/A"

    # Price
    price_tag = item.find("span", class_="a-price-whole")
    price = price_tag.get_text(strip=True) if price_tag else "N/A"

    # Rating
    rating_tag = item.find("span", class_="a-icon-alt")
    rating = rating_tag.get_text(strip=True) if rating_tag else "N/A"

    # Image URL
    img_tag = item.find("img")
    image = img_tag.get("src", "N/A") if img_tag else "N/A"

    # Ad / Organic
    text = item.get_text().lower()
    result_type = "Ad" if "sponsored" in text else "Organic"

    products.append({
        "Title": title,
        "Price": price,
        "Rating": rating,
        "Image": image,
        "Result Type": result_type
    })

df = pd.DataFrame(products)

timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
filename = f"amazon_laptops_{timestamp}.csv"

df.to_csv(filename, index=False, encoding="utf-8-sig")

print(f"\nCSV saved successfully: {filename}")
print(f"Total Products: {len(df)}")

try:
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()
except Exception as e:
    print("Error:", e)
    exit()