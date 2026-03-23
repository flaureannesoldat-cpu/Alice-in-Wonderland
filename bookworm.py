import requests
import os
import csv
import argparse
import re
from collections import Counter



from tools_nlp import clean_text, normalize, obtenir_tag_wordnet, postag, tokenize
from topics_f import topics, topics_lda, topics_lsa
from similar import similary, cluster_kmeans, plot_elbow_method, plot_dendrogram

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
    parser.add_argument("--topics", type=int, help="Topic top 10 from each section")
    parser.add_argument("--topics_lda", type=int, help="Topic with LDA model")
    parser.add_argument("--topics_lsa", type=int, help="Topic with LSA model")
    parser.add_argument("--similar", type=int, help="Books similar")
    parser.add_argument("--kmeans", action='store_true', help="Groups books in category")
    parser.add_argument("--elbow", action="store_true", help="Graphique de la méthode du coude pour K-Means")
    parser.add_argument("--tree", action="store_true", help="Dendrogramme (Clustering Hiérarchique)")
    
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
        
    elif args.topics_lda:
        topics_lda(args.topics_lda)
        
    elif args.topics_lsa:
        topics_lsa(args.topics_lsa)
        
    elif args.similar:
        print(similary(args.similar))
    
    elif args.kmeans:
        cluster_kmeans(num_clusters=3)
        
    elif args.elbow:
        plot_elbow_method()
        
    elif args.tree:
        plot_dendrogram()
    
    else:
        print("Use --help to get help.")

if __name__ == "__main__":
    main()
