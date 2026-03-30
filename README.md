![banner](banner.png)

## Project's Goal
NLP tool to analyze books from Project Gutenberg.

NLP-based system for analyzing literature from Project Gutenberg using topic modeling, similarity analysis, and clustering.

## Install

1. `python3 -m venv venv`
2. `source venv/bin/activate`
3. `pip install -r requirements.txt`

# Dependencies
```
pip install -r requirements.txt
```
# Project structure
```
├── lib/
│   ├── __init__.py
│   ├── card.py
│   ├── entities.py
│   ├── lexdiv.py
│   ├── scrapper.py
│   ├── similar.py
│   ├── summarize.py
│   ├── tools_nlp.py
│   └── topics_f.py
├── books/
├── venv/
├── .gitignore
├── banner.png
├── bookworm.py      # Main entry point
├── README.md
├── requirements.txt
```
# How to run the components
# Get book info
```
python bookworm.py --info <book_id>
```
# Download book
```
python bookworm.py --download <book_id>
```
# Extract topics
```
python bookworm.py --topics <book_id>
python bookworm.py --topics_lda <book_id>
python bookworm.py --topics_lsa <book_id>
```
# Find similar books
```
python bookworm.py --similar <book_id>
```
# Clustering & visualization
```
python bookworm.py --kmeans
python bookworm.py --elbow
python bookworm.py --tree
```
