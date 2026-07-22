import requests
from bs4 import BeautifulSoup
import pandas as pd

# Fiction category
base_url = "http://books.toscrape.com/catalogue/category/books/fiction_10/"

pages = [
    base_url + "index.html",
    base_url + "page-3.html"
]

books = []

rating_map = {
    "One": 1,
    "Two": 2,
    "Three": 3,
    "Four": 4,
    "Five": 5
}

headers = {
    "User-Agent": "Mozilla/5.0"
}

for page in pages:
    try:
        response = requests.get(page, headers=headers, timeout=10)
        response.encoding = "utf-8"
        response.raise_for_status()

        soup = BeautifulSoup(response.text, "html.parser")

        all_books = soup.find_all("article", class_="product_pod")

        for book in all_books:
            title = book.h3.a["title"]
            price = book.find("p", class_="price_color").text
            availability = book.find("p", class_="instock availability").get_text(strip=True)
            rating = rating_map[book.find("p")["class"][1]]

            books.append({
                "Title": title,
                "Price": price,
                "Availability": availability,
                "Rating": rating
            })

        print(f"Scraped: {page}")

    except requests.exceptions.RequestException as e:
        print(f"Error while scraping {page}")
        print(e)

df = pd.DataFrame(books)

df.to_csv("fiction_books.csv", index=False)

print("\nData saved successfully!")
print(df)