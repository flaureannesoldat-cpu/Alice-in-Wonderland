import requests
import os
import csv
import argparse
import re
from gensim import corpora
from collections import Counter
from tools_nlp import clean_text, normalize, obtenir_tag_wordnet, postag, tokenize
import gensim
from gensim.utils import simple_preprocess
from gensim.parsing.preprocessing import STOPWORDS
from gensim.models import CoherenceModel, LsiModel

import nltk
from nltk.stem.porter import *

nltk.download('wordnet')
nltk.download('omw-1.4')

    
BOOKS_DIR = "books"
CATALOG_FILE  = "books/catalog/catalog.csv"



def topics(book_id):
    filepath = f"{BOOKS_DIR}/{book_id}.txt"
    
    if not os.path.exists(filepath):
        print(f"Error : {book_id} not found")
        return
    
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


#LDA, modèle probabiliste


def topics_lda(book_id):
    filepath = f"{BOOKS_DIR}/{book_id}.txt"
    
    if not os.path.exists(filepath):
        print(f"Error : {book_id} not found")
        return
    
    with open(filepath, "r", encoding="utf-8") as f:
        raw_text = f.read()    
        
    #découpe et nettoyage du livre en chapitre
    texte = clean_text(raw_text, lower=True)
    morceau = re.split(r'chapter\s+[ivxlcdm]+[\.\s]*', texte)
    milieu = len(morceau) // 2
    chapters = morceau[milieu + 1:]
    
    #préparation des mots, pour chaque chapitre on netttoie
    processed_chapters = []
    for t in chapters:
        
        tokens = tokenize(t, punct=True, stop=True)
        tokens_normalizes = normalize(tokens, use_stem=False)
        processed_chapters.append(tokens_normalizes)
        
    dictionary = gensim.corpora.Dictionary(processed_chapters)
    bow_corpus = [dictionary.doc2bow(doc) for doc in processed_chapters]
    lda_model = gensim.models.LdaMulticore(bow_corpus, num_topics = 5, id2word = dictionary, passes = 50)
    
    topics_clean = []
    
    for idx, topic in lda_model.show_topics(formatted=False, num_words=10):
        mots = [word[0] for word in topic]
        topics_clean.append(mots)
        print(f"Topic {idx + 1}: {', '.join(mots)}")
        
    return topics_clean


#LSA, modèle algèbrique

def topics_lsa(book_id):
    filepath = f"{BOOKS_DIR}/{book_id}.txt"
    
    if not os.path.exists(filepath):
        print(f"Error : {book_id} not found")
        return
    
    with open(filepath, "r", encoding="utf-8") as f:
        raw_text = f.read()    
        
    #découpe et nettoyage du livre en chapitre
    texte = clean_text(raw_text, lower=True)
    morceau = re.split(r'chapter\s+[ivxlcdm]+[\.\s]*', texte)
    milieu = len(morceau) // 2
    chapters = morceau[milieu + 1:]
    
    #préparation des mots, pour chaque chapitre on netttoie
    processed_chapters = []
    for t in chapters:
        
        tokens = tokenize(t, punct=True, stop=True)
        tokens_normalizes = normalize(tokens, use_stem=False)
        processed_chapters.append(tokens_normalizes)
       
    dictionary = corpora.Dictionary(processed_chapters)
    doc_term_matrix = [dictionary.doc2bow(doc) for doc in processed_chapters]
    
    
    lsa_model =  LsiModel(doc_term_matrix, num_topics=5, id2word = dictionary)
    
    topics_clean = []
    
    for idx, topic in lsa_model.show_topics(formatted=False, num_words=10):
        mots = [word[0] for word in topic]
        topics_clean.append(mots)
        print(f"Topic {idx + 1}: {', '.join(mots)}")
        
    return topics_clean