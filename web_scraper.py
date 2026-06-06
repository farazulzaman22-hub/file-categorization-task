import requests
from bs4 import BeautifulSoup
import csv
import time

books_data = []

try:

    url = "https://books.toscrape.com/"

    response = requests.get(url)

    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    books = soup.find_all("article", class_="product_pod")[:20]

    for book in books:

        title = book.h3.a["title"]

        price = book.find("p", class_="price_color").text

        rating = book.find("p")["class"][1]

        books_data.append([title, price, rating])

    time.sleep(1)

except requests.exceptions.RequestException as e:

    print(f"Page failed to load: {e}")

print("\n{:<60} {:<15} {:<15}".format("TITLE", "PRICE", "RATING"))
print("-" * 90)

for book in books_data:

    print("{:<60} {:<15} {:<15}".format(
        book[0][:55],
        book[1],
        book[2]
    ))

with open("books.csv", "w", newline="", encoding="utf-8") as file:

    writer = csv.writer(file)

    writer.writerow(["Title", "Price", "Rating"])

    writer.writerows(books_data)

print("\nData exported to books.csv successfully!")