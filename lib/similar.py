
import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from lib.tools_nlp import clean_text, normalize, tokenize

BOOKS_DIR = "books"
CATALOG_FILE  = "books/catalog/catalog.csv"

corpus = {
    11: "Alice's Adventures in Wonderland",
    12: "Through the Looking-Glass",
    16: "Peter Pan",
    55: "The Wonderful Wizard of Oz",
    113: "The Secret Garden",
    120: "Treasure Island",
    236: "The Jungle Book",
    108: "The Return of Sherlock Holmes",
    834: "The Memoirs of Sherlock Holmes",
    863: "The Mysterious Affair at Styles",
    1661: "The Adventures of Sherlock Holmes",
    61262: "Poirot Investigates",
    69087: "The murder of Roger Ackroyd",
    70114: "The Big Four",
    35: "The Time Machine",
    36: "The War of the Worlds",
    84: "Frankenstein; Or, The Modern Prometheus",
    159: "The island of Doctor Moreau",
    164: "Twenty Thousand Leagues under the Sea",
    345: "Dracula",
    68283: "The call of Cthulhu"
}

# categories = {
#     11: "children", 12: "children", 16: "children", 55: "children",
#     113: "children", 120: "children", 236: "children",
#     108: "crime", 834: "crime", 863: "crime", 1661: "crime",
#     61262: "crime", 69087: "crime", 70114: "crime",
#     35: "scifi", 36: "scifi", 84: "scifi", 159: "scifi",
#     164: "scifi", 345: "scifi", 68283: "scifi"
# }




def download_corpus(corpus):
    from lib.scrapper import download_book
    for c in corpus.keys():
        filepath = f"{BOOKS_DIR}/{c}.txt"
        
        if not os.path.exists(filepath):
            download_book(c)
     
     
     
     
     
            
def similary(book_id):
    download_corpus(corpus)    
    texte_corpus = []
    for c in corpus.keys():
        filepath = f"{BOOKS_DIR}/{c}.txt"
        
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        texte_propre = clean_text(content, lower=True)
        words = tokenize(texte_propre, sent=False, punct=True, stop=True)
        words_normalize = normalize(words, use_stem=True)
        
        contenu = " ".join(words_normalize)
        # CATEGORY_WEIGHT = 200
        # contenu = " ".join(words_normalize) + (" " + categories[c]) * CATEGORY_WEIGHT
        texte_corpus.append(contenu)

    tfidf = TfidfVectorizer(max_df=0.6, min_df=2, ngram_range=(1,2))
    result = tfidf.fit_transform(texte_corpus)

    matrice_similar = cosine_similarity(result)
    
    liste_id = list(corpus.keys())
    index_cible = liste_id.index(book_id)
    
    score = matrice_similar[index_cible]
    
    x = list(zip(score, corpus))
    
    final = sorted(x, reverse=True)
    
    reco = []
    
    for score, id_book in final[1:6]:
        title = corpus[id_book]
        reco.append(title)
        
    return reco

def run(book_id):
    import json
    print(json.dumps(similary(book_id), indent=2))