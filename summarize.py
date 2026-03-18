import urllib.request
import argparse

def get_gutenberg(book_id):
    url = f"https://www.gutenberg.org/cache/epub/{book_id}/pg{book_id}.txt"
    req = urllib.request.urlopen(url).read().decode('utf-8')
    return req

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description='im here to summarize')
    parser.add_argument('--summarize', type=int)
    args = parser.parse_args()

    if args.summarize is not None:
        res = get_gutenberg(args.summarize)
        print(res[:500])

        marq = "*** START OF THE PROJECT GUTENBERG EBOOK 11 ***"
        deb = res.find(marq)
        index = res.find("***", deb + len(marq)) + 3
        end = res.find("*** END OF THE PROJECT GUTENBERG EBOOK 11 ***")
        clean = res[index:end]