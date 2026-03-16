#!/usr/bin/env python3
import argparse
import csv 
import urllib.request
import re
from tokenize import tokenize
import nltk
from nltk.stem import PorterStemmer, WordNetLemmatizer
from nltk.corpus import wordnet

nltk.download('punkt')
nltk.download('wordnet')
nltk.download('omw-1.4')
nltk.download('averaged_perceptron_tagger_eng')

parser = argparse.ArgumentParser(
                    description='informations livres')

parser.add_argument('--info', type=int)
parser.add_argument('--download', type=int)
parser.add_argument('--clean', type=str)
parser.add_argument('--lower', action='store_true')
parser.add_argument('--tokenize', type=str)
parser.add_argument('--sent', action="store_true")
parser.add_argument('--stop', action="store_true")
parser.add_argument('--punct', action="store_true")
parser.add_argument('--postag', type=str)
parser.add_argument('--normalize', type=str)
parser.add_argument('--stem', action="store_true")


args=parser.parse_args()

if args.info is not None:
    with open('pg_catalog.csv', mode='r', encoding='utf-8') as file:
        lecteur=csv.DictReader(file)
        for i in lecteur:
            if int(i['Text#'])== args.info:
                livres_infos={
                    'id':i['Text#'],
                    'title': i['Title'],
                    'authors':i["Authors"],
                    'bookshelves':i['Bookshelves']
                    }
                print(livres_infos)
                break
            
if args.download is not None:
    url=f"https://www.gutenberg.org/cache/epub/{args.download}/pg{args.download}.txt"
    urllib.request.urlretrieve(url, f"{args.download}.txt")

if args.clean is not None:
    if args.lower:
        args.clean=args.clean.lower()
    args.clean=re.sub(r'\s+', ' ', args.clean)
    
    
    balise_debut='*** START'
    balise_fin='*** END'
    
    debut_index=args.clean.find(balise_debut)
    fin_index=args.clean.find(balise_fin)
    
    if debut_index!=-1 and fin_index!=-1:
        debut=debut_index+len(balise_debut)
        args.clean=args.clean[debut:fin_index]
        
    print(args.clean)
    
if args.tokenize is not None:
    texte = args.tokenize.replace('\n', ' ').replace('\r', ' ')
    
    if args.sent:
        tokens=[t.strip() for t in re.split(r'[.!?]', texte) if t.strip()]
        pass
    else:
        tokens=texte.split()

    if args.punct:
        tokens = [re.sub(r'[^\w\s]', '', i) for i in tokens]

        
    stop_words=["i", "me", "my", "myself", "we", "our", "ours", "ourselves", "you", "your", "yours", "yourself", "yourselves", "he", "him", "his", "himself", 
                "she", "her", "hers", "herself", "it", "its", "itself", 
                "they", "them", "their", "theirs", "themselves", "what", 
                "which", "who", "whom", "this", "that", "these", "those", "am", "is", "are", "was", 
                "were", "be", "been", "being", "have", "has", "had", "having", "do", "does", "did", "doing", "a", 
                "an", "the", "and", "but", "if", "or", "because", "as", "until", "while", "of", "at", "by", "for", 
                "with", "about", "against", "between", "into", "through", "during", "before", "after", "above", "below", 
                "to", "from", "up", "down", "in", "out", "on", "off", "over", "under", "again", "further", "then", "once", 
                "here", "there", "when", "where", "why", "how", "all", "any", "both", "each", "few", "more", "most", "other", 
                "some", "such", "no", "nor", "not", "only", "own", "same", "so", "than", "too", "very", "s", "t", "can", "will", 
                "just", "don", "should", "now"]    
    
    if args.stop:
        tokens=[t for t in tokens if t not in stop_words and t]
        
   
    print(tokens)
  
if args.postag is not None:
    mots=args.postag.split()
    result=nltk.pos_tag(mots)
    
    print(result)
    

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
    
if args.normalize is not None:
    mots = args.normalize.split()
    
    if args.stem:
        stemmer = PorterStemmer()
        resultat = [stemmer.stem(m.lower()) for m in mots]
        print(resultat)
        
    else:
        lemmatizer = WordNetLemmatizer()
        
        mots_avec_tags = nltk.pos_tag(mots)
        
        resultat = []

        for mot, tag in mots_avec_tags:
            tag_wn = obtenir_tag_wordnet(tag)
            lemme = lemmatizer.lemmatize(mot, pos=tag_wn)
            resultat.append(lemme)
            
        print(resultat)