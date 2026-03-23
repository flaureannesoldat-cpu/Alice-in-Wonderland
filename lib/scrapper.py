import requests
import os
import csv

BOOKS_DIR = "books"
CATALOG_FILE = "books/catalog/catalog.csv"

def get_book_info(book_id):
    with open(CATALOG_FILE, newline='', encoding="utf-8") as csvfile:
        reader = csv.DictReader(csvfile)

        for row in reader:
            if row["Text#"] == str(book_id):
                info = {
                    "id": row["Text#"],
                    "title": row["Title"],
                    "authors": row["Authors"],
                    "bookshelves": row["Bookshelves"]
                }
                return info
    return None

def download_book(book_id):
    os.makedirs(BOOKS_DIR, exist_ok=True)

    url = f"https://www.gutenberg.org/files/{book_id}/{book_id}-0.txt"
    filepath = f"{BOOKS_DIR}/{book_id}.txt"

    try:
        r = requests.get(url)
        r.raise_for_status()

        with open(filepath, "w", encoding="utf-8") as f:
            f.write(r.text)

        print(f"Book {book_id} downloaded to {filepath}")

    except requests.exceptions.RequestException:
        print("Error downloading book")
