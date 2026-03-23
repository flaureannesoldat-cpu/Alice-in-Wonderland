import csv
import json
from collections import Counter

BOOKS_DIR = "books"
CATALOG_FILE = "books/catalog/catalog.csv"

def run(book_id):
    display_metrics(book_id)

def display_metrics(book_id):
    print(json.dumps(get_metrics(book_id), indent=2))

def get_metrics(book_id):
    with open(f"{BOOKS_DIR}/{book_id}.txt", encoding='utf-8') as f:
        txt = f.read()

        tokens = txt.split()                                # liste de tous les mots du texte

        tok_nbr = len(tokens)                               # nombre total de mots
        typ = len(set(tokens))                              # nombre de mots distincts
        freq = Counter(tokens)                              # fréquence de chaque mot
        hap = len([w for w, c in freq.items() if c == 1])   # nombre de mots apparaissant une seule fois
        ttr = typ/tok_nbr                                   # ratio types/tokens : proportion de mots uniques
        mwl = sum(len(w) for w in tokens) / tok_nbr         # longueur moyenne des mots
        mwf = tok_nbr/typ                                   # fréquence moyenne des mots

        res = {
            "tok": tok_nbr,
            "typ": typ,
            "hap": hap,
            "ttr": ttr,
            "mwl": mwl,
            "mwf": mwf
        }

        return res
    return None