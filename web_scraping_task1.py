import requests
from bs4 import BeautifulSoup
import pandas as pd
import time

START_URL = "https://books.toscrape.com/"
HEADERS = {"User-Agent": "Mozilla/5.0 (CodeAlpha educational web scraping project)"}

records = []
url = START_URL
page_number = 0

while url:
    page_number += 1
    print(f"Scraping page {page_number}...")

    response = requests.get(url, headers=HEADERS, timeout=15)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.select("article.product_pod"):
        title_tag = book.select_one("h3 a")
        price_tag = book.select_one("p.price_color")
        availability_tag = book.select_one("p.availability")
        rating_tag = book.select_one("p.star-rating")

        title = title_tag.get("title", "").strip() if title_tag else ""
        price = price_tag.get_text(strip=True) if price_tag else ""
        availability = availability_tag.get_text(" ", strip=True) if availability_tag else ""

        rating = ""
        if rating_tag:
            classes = rating_tag.get("class", [])
            if len(classes) > 1:
                rating = classes[1]

        records.append({
            "Book Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

    next_link = soup.select_one("li.next a")
    if next_link:
        url = requests.compat.urljoin(url, next_link.get("href"))
        time.sleep(0.5)
    else:
        url = None

df = pd.DataFrame(records)
df.to_csv("books_scraped_dataset.csv", index=False)

print("\nScraping completed successfully.")
print("Total records:", len(df))
print("Dataset saved as: books_scraped_dataset.csv")
print("\nFirst 10 records:")
print(df.head(10).to_string(index=False))
