import urllib.request
import argparse
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer
import nltk

def get_gutenberg(book_id):
    url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}-0.txt"
    req = urllib.request.urlopen(url).read().decode('utf-8')
    return req

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='im here to summarize')
    parser.add_argument('--summarize', type=int)
    args = parser.parse_args()

    if args.summarize is not None:
        res = get_gutenberg(args.summarize)
        print(res)

        marq = f"*** START OF THE PROJECT GUTENBERG EBOOK {args.summarize}***"
        deb = res.find(marq)
        index = res.find("***", deb + len(marq)) + 3
        end = res.find(f"*** END OF THE PROJECT GUTENBERG EBOOK {args.summarize}***")
        clean = res[index:end]
        print(clean)
def summarize_text(text, count = 3):
    parser_s = PlaintextParser.from_string(text, Tokenizer("english"))
    doc = parser_s.document
    summarizer = LsaSummarizer()
    summary = summarizer(doc, count)
    return " ".join([str(s) for s in summary])
    