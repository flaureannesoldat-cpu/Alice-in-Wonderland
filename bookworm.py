import argparse
from lib import summarize, lexdiv, scrapper, card, similar, topics_f, entities

def main():
    parser = argparse.ArgumentParser()

    # Boostrap (dl/info)
    parser.add_argument("--info", type=int, help="Get book info.")
    parser.add_argument("--download", type=int, help="Download book.")

    # Core
    parser.add_argument("--lexdiv", type=int, help="Author's Linguistic style.")
    parser.add_argument("--summarize", type=int, help="Summarize a book.")
    parser.add_argument("--card", type=int, help="Gathers information about a book.")
    parser.add_argument("--similar", type=int, help="Find similar books.")
    parser.add_argument("--topics", type=int, help="Extract topics from a book.")
    parser.add_argument("--entities", type=int, help="Extract named entities from a book.")

    args = parser.parse_args()

    if args.info:
        info = scrapper.get_book_info(args.info)
        if info:
            print(info)
        else:
            print("Book not found")
    elif args.download:
        scrapper.download_book(args.download)
    elif args.lexdiv:
        lexdiv.run(args.lexdiv)
    elif args.summarize:
        summarize.run(args.summarize)
    elif args.card:
        card.run(args.card)
    elif args.similar:
        similar.run(args.similar)
    elif args.topics:
        topics_f.run(args.topics)
    elif args.entities:
        entities.run(args.entities)
    else:
        print("Use --help to get help.")

if __name__ == "__main__":
    main()
