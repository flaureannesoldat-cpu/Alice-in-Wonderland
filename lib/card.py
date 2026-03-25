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

    print("info...", flush=True)
    info = scrapper.get_book_info(book_id)
    print("lexdiv...", flush=True)
    lex = lexdiv.get_metrics(book_id)
    print("topics...", flush=True)
    top = topics_f.topics(book_id)
    print("entities...", flush=True)
    ent = entities.extract_entities(book_id)
    print("summary...", flush=True)
    summ = sum.summarize_text(text)
    print("similar...", flush=True)
    sim = similar.similary(book_id)
    print("done.", flush=True)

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