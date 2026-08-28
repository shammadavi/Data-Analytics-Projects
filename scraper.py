import requests
from bs4 import BeautifulSoup
import pandas as pd
from urllib.parse import urljoin

base_url = "https://books.toscrape.com/catalogue/page-{}.html"

books = []

# Scrape all 50 pages
for page in range(1, 51):

    url = base_url.format(page)

    print(f"Scraping page {page}...")

    response = requests.get(url)

    if response.status_code != 200:
        print(f"Could not access page {page}")
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    for book in soup.select("article.product_pod"):

        # Book name
        name = book.h3.a["title"]

        # Price
        price = book.select_one(".price_color").text.strip()
        price = price.replace("£", "").replace("Â", "")
        price = float(price)

        # Rating
        rating_text = book.select_one("p.star-rating")["class"][1]

        rating_map = {
            "One": 1,
            "Two": 2,
            "Three": 3,
            "Four": 4,
            "Five": 5
        }

        rating = rating_map[rating_text]

        # Availability
        availability = book.select_one(".availability").text.strip()

        # Product URL
        book_url = book.h3.a["href"]
        book_url = urljoin(url, book_url)

        books.append({
            "Book Name": name,
            "Price": price,
            "Rating": rating,
            "Availability": availability,
            "Book URL": book_url
        })

# Convert to DataFrame
df = pd.DataFrame(books)

# Remove duplicate books
df = df.drop_duplicates(subset=["Book Name"])

# Save cleaned data
df.to_csv(
    "all_books_cleaned.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\n--------------------------------")
print("SCRAPING COMPLETED!")
print("--------------------------------")
print("Total books:", len(df))
print("Data saved as: all_books_cleaned.csv")
print("--------------------------------")

print("\nFirst 10 records:")
print(df.head(10))