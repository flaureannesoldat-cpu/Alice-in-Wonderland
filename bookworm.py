import requests
import os
import csv
import argparse
import re
from collections import Counter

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
        
        
def topics(book_id):
    filepath = f"{BOOKS_DIR}/{book_id}.txt"
    
    if not os.path.exists(filepath):
        print(f"Error : {book_id} not found")
    
    with open(filepath, "r", encoding="utf-8") as f:
        raw_text = f.read()
        
     
    texte = clean_text(raw_text, lower=True)
    morceau = re.split(r'chapter\s+[ivxlcdm]+[\.\s]*', texte)
    
    
    milieu = len(morceau) // 2
    
    
    chapters = morceau[milieu + 1:]
    
    dict_topics = {}
   
    for i, t in enumerate(chapters, start=1):
        
        tokens = tokenize(t, punct=True, stop=True)
        tokens_normalizes = normalize(tokens, use_stem=False)
        
        words_count = Counter(tokens_normalizes).most_common(10)
        top_words = []
        
        for m in words_count:
            top_words.append(m[0])
        dict_topics[i] = top_words
        
    return dict_topics
   
    
def display_help():
    print("help")

def main():
    parser = argparse.ArgumentParser()

    # Boostrap (dl/info)
    parser.add_argument("--info", type=int, help="Get book info")
    parser.add_argument("--download", type=int, help="Download book") 
    
    # Core
    parser.add_argument("--lexdiv", type=int, help="Author's Linguistic style")
    parser.add_argument("--topics", type=int, help="Topic top 10 from each section")
    args = parser.parse_args()

    if args.info:
        info = get_book_info(args.info)
        if info:
            print(info)
        else:
            print("Book not found")
    elif args.download:
        download_book(args.download)
        
    elif args.topics:
        print(topics(args.topics))
        
    else:
        print("Use --help to get help.")

if __name__ == "__main__":
    main()
