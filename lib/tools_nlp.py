#!/usr/bin/env python3
import argparse
import csv 
import urllib.request
import re
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import wordnet

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('averaged_perceptron_tagger_eng')



stop_words=set(["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", 
                "she", "her", "hers", "herself", "it", "its", "itself", 
                "they", "them", "their", "theirs", "themselves", "what", 
                "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", 
                "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", 
                "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", 
                "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", 
                "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", 
                "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", 
                "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "can", "will", 
                "just", "don", "should", "now"])   

def clean_text(text, lower=False):
    match_start = re.search(r'\*\*\* START.*?\*\*\*', text)
    match_end = re.search(r'\*\*\* END.*?\*\*\*', text)
    
    if match_start and match_end:
        text = text[match_start.end():match_end.start()].strip()
        

    match_chap1 = re.search(r'CHAPTER\s+[I1]\.?', text, re.IGNORECASE)
    if match_chap1:
        text = text[match_chap1.start():]

    # balise_debut='*** START'
    # balise_fin='*** END'
    
    # debut_index=text.find(balise_debut)
    # fin_index=text.find(balise_fin)
    
    # if debut_index!=-1 and fin_index!=-1:
    #     debut = text.find('\n', debut_index) + 1 
    #     text = text[debut:fin_index].strip()
    if lower:
        text=text.lower()
    text=re.sub(r'\s+', ' ', text)
       
        
    return text
    
    
def tokenize(text, sent=False, punct=False, stop=False):  
    text_clean = text.replace('\n', ' ').replace('\r', ' ')
    
    if sent:
        tokens=[t.strip() for t in re.split(r'[.!?]', text_clean) if t.strip()]
        pass
    else:
        tokens=text_clean.split()

    if punct:
        tokens = [re.sub(r'[^\w\s]', '', i) for i in tokens]
        tokens = [t for t in tokens if t]
        

    
    if stop:
        tokens=[t for t in tokens if t.lower() not in stop_words]
        
   
    return tokens
 
 
def postag(words):
    return nltk.pos_tag(words)
    
    
    

def obtenir_tag_wordnet(nltk_tag):
    if nltk_tag.startswith('J'):
        return wordnet.ADJ
    elif nltk_tag.startswith('V'):
        return wordnet.VERB
    elif nltk_tag.startswith('N'):
        return wordnet.NOUN
    elif nltk_tag.startswith('R'):
        return wordnet.ADV
    else:
        return wordnet.NOUN
    
    
def normalize(words, use_stem=False):
    if use_stem:
        stemmer = PorterStemmer()
        return [stemmer.stem(m.lower()) for m in words]    
    else:
        lemmatizer = WordNetLemmatizer()
        
        mots_avec_tags = nltk.pos_tag(words)
        
        resultat = []

        for mot, tag in mots_avec_tags:
            tag_wn = obtenir_tag_wordnet(tag)
            lemme = lemmatizer.lemmatize(mot, pos=tag_wn)
            resultat.append(lemme)
            
        return resultat