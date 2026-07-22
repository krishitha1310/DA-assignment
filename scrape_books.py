import requests
from bs4 import BeautifulSoup
import pandas as pd

category = "sequential-art_5"


urls = [
    f"https://books.toscrape.com/catalogue/category/books/{category}/index.html",
    f"https://books.toscrape.com/catalogue/category/books/{category}/page-3.html"
]

books = []

# Visit each page
for url in urls:
    response = requests.get(url)

    if response.status_code != 200:
        print("Page not found:", url)
        continue

    soup = BeautifulSoup(response.text, "html.parser")

    # Find all books on the page
    all_books = soup.find_all("article", class_="product_pod")

    for book in all_books:
        title = book.h3.a["title"]
        price = book.find("p", class_="price_color").text
        availability = book.find("p", class_="instock availability").text.strip()
        rating = book.find("p", class_="star-rating")["class"][1]

        books.append({
            "Title": title,
            "Price": price,
            "Availability": availability,
            "Rating": rating
        })

# Create DataFrame
df = pd.DataFrame(books)

# Save to CSV
df.to_csv("Sequential_Art_Books.csv", index=False)

print(df)
print("\nCSV file 'Sequential_Art_Books.csv' created successfully!")