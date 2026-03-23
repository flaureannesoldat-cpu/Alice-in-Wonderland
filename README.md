# Alice in Wonderland

![banner](banner.png)

## Project's Goal
NLP tool to analyze books from Project Gutenberg.

## Install

1. `python3 -m venv venv`
2. `source venv/bin/activate`
3. `pip3 install -r requirements.txt`

## Usage

```bash
python3 bookworm.py --download <ID>   # Download a book
python3 bookworm.py --info <ID>       # Book metadata
python3 bookworm.py --lexdiv <ID>     # Lexical diversity metrics
python3 bookworm.py --summarize <ID>  # Text summary
python3 bookworm.py --topics <ID>     # Topic extraction
python3 bookworm.py --similar <ID>    # Similar books
python3 bookworm.py --card <ID>       # Full book card
```
