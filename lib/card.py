import lib.lexdiv as lexdiv
import lib.scrapper as scrapper
import lib.summarize as sum
import lib.topics_f as topics_f
import lib.similar as similar
import lib.entities as entities
import json

def run(book_id):
    display_metrics(book_id)

def get_metrics(book_id):

    with open(f"books/{book_id}.txt", encoding='utf-8') as f:
        text = f.read()

    print("Extracting all informations...")
    info = scrapper.get_book_info(book_id)
    lex = lexdiv.get_metrics(book_id)
    top = topics_f.topics(book_id)
    ent = entities.extract_entities(book_id)
    summ = sum.summarize_text(text)
    sim = similar.similary(book_id)

    res = {
        "info": info,
        "lexdiv": lex,
        "topics": top,
        "entities": ent,
        "summary": summ,
        "similar": sim
    }

    return res

def display_metrics(book_id):
    print(json.dumps(get_metrics(book_id), indent=2))