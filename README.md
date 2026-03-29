# Alice in Wonderland 

NLP-based system for analyzing literature from Project Gutenberg using topic modeling, similarity analysis, and clustering.

# Project structure
```
├── bookworm.py      # Main entry point
├── tools_nlp.py     # Text processing utilities
├── topics_f.py      # Topic extraction (LDA, LSA)
├── similar.py       # Similarity & clustering
├── books/           # Downloaded texts
└── Diagram/         # Visualization outputs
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
# Example 
```
python bookworm.py --download 11
python bookworm.py --similar 11
```
# Dependencies
```
pip install -r requirements.txt
```
