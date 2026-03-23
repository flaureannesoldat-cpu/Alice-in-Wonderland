import argparse
from lib import summarize, lexdiv, scrapper, card

def main():
    parser = argparse.ArgumentParser()

    # Boostrap (dl/info)
    parser.add_argument("--info", type=int, help="Get book info.")
    parser.add_argument("--download", type=int, help="Download book.")

    # Core
    parser.add_argument("--lexdiv", type=int, help="Author's Linguistic style.")
    parser.add_argument("--summarize", type=int, help="Summarize a book.")
    parser.add_argument("--card", type=int, help="Gathers information about a book.")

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
    else:
        print("Use --help to get help.")

if __name__ == "__main__":
    main()
