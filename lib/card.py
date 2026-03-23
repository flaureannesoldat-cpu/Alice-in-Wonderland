import lib.lexdiv as lexdiv
import lib.scrapper as scrapper
import lib.summarize as sum
import json

def run(book_id):
    display_metrics(book_id)

def get_metrics(book_id):

    with open(f"books/{book_id}.txt", encoding='utf-8') as f:
        text = f.read()

    res = {
        "info": scrapper.get_book_info(book_id),
        "lexdiv": lexdiv.get_metrics(book_id),
        "topics": "TODO",
        "entities": "TODO",
        "summary": sum.summarize_text(text),
        "similar": "TODO"
    }

    return res

def display_metrics(book_id):
    print(json.dumps(get_metrics(book_id), indent=2))