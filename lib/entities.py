import nltk 
from lib.tools_nlp import clean_text, tokenize

BOOKS_DIR = "books"
from nltk.chunk import ne_chunk

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('maxent_ne_chunker_tab')
nltk.download('words')

def extract_entities(book_id):
    with open(f"{BOOKS_DIR}/{book_id}.txt", encoding='utf-8') as f:
        text = f.read()
    clean = clean_text(text)

    characters = set()
    locations = set()
    sentences = tokenize(clean, sent=True)[:50]
    for sentence in sentences:
        words = tokenize(sentence)
        tags = nltk.pos_tag(words)
        tree = ne_chunk(tags)

        for element in tree:
            if isinstance(element, nltk.Tree):
                label = element.label()
                name = " ".join(word for word, tag in element.leaves())
                if label == 'PERSON':
                    characters.add(name)
                if label in ('GPE','LOCATION'):
                    locations.add(name)

    return {"characters": list(characters), "locations": list(locations)}

def run(book_id):
    import json
    print(json.dumps(extract_entities(book_id), indent=2))