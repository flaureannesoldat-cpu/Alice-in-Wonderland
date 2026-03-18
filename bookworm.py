import requests
import os
import csv
import argparse

from tools_nlp import clean_text, normalize, obtenir_tag_wordnet, postag, tokenize

BOOKS_DIR = "books"
CATALOG_FILE  = "books/catalog/catalog.csv"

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

def display_help():
    print("help")

def main():
    parser = argparse.ArgumentParser()

    # Boostrap (dl/info)
    parser.add_argument("--info", type=int, help="Get book info")
    parser.add_argument("--download", type=int, help="Download book") 
    
    # Core
    parser.add_argument("--lexdiv", type=int, help="Author's Linguistic style")

    args = parser.parse_args()

    if args.info:
        info = get_book_info(args.info)
        if info:
            print(info)
        else:
            print("Book not found")
    elif args.download:
        download_book(args.download)
    else:
        print("Use --help to get help.")

if __name__ == "__main__":
    main()
