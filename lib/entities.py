import nltk 
from tools_nlp import clean_text, tokenize
from summarize import get_gutenberg
from nltk.chunk import ne_chunk

nltk.download('punkt')
nltk.download('averaged_perceptron_tagger')
nltk.download('maxent_ne_chunker')
nltk.download('words')

def extract_entities(book_id):
    text = get_gutenberg(book_id)
    clean = clean_text(text)

    characters = set()
    locations = set()
    sentences = tokenize(clean, sent=True)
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