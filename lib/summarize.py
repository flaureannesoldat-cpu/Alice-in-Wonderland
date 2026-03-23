import urllib.request
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
import nltk
nltk.download('punkt_tab', quiet=True)

def get_gutenberg(book_id):
    url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"
    req = urllib.request.urlopen(url).read().decode('utf-8')
    return req

def summarize_text(text, count = 3):
    parser_s = PlaintextParser.from_string(text, Tokenizer("english"))
    doc = parser_s.document
    summarizer = LsaSummarizer()
    summary = summarizer(doc, count)
    return " ".join([str(s) for s in summary])

def run(book_id):
    res = get_gutenberg(book_id)

    marq = f"*** START OF THE PROJECT GUTENBERG EBOOK {book_id}***"
    deb = res.find(marq)
    index = res.find("***", deb + len(marq)) + 3
    end = res.find(f"*** END OF THE PROJECT GUTENBERG EBOOK {book_id}***")
    clean = res[index:end]

    print(summarize_text(clean))
