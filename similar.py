import os
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from sklearn.cluster import KMeans
import matplotlib.pyplot as plt
from scipy.cluster.hierarchy import dendrogram, linkage

from tools_nlp import clean_text, normalize, tokenize

BOOKS_DIR = "books"
CATALOG_FILE  = "books/catalog/catalog.csv"

corpus = {
    11: "Alice's Adventures in Wonderland",
    12: "Through the Looking-Glass",
    16: "Peter Pan",
    55: "The Wonderful Wizard of Oz",
    113: "The Secret Garden",
    120: "Treasure Island",
    236: "The Jungle Book",
    108: "The Return of Sherlock Holmes",
    834: "The Memoirs of Sherlock Holmes",
    863: "The Mysterious Affair at Styles",
    1661: "The Adventures of Sherlock Holmes",
    61262: "Poirot Investigates",
    69087: "The murder of Roger Ackroyd",
    70114: "The Big Four",
    35: "The Time Machine",
    36: "The War of the Worlds",
    84: "Frankenstein; Or, The Modern Prometheus",
    159: "The island of Doctor Moreau",
    164: "Twenty Thousand Leagues under the Sea",
    345: "Dracula",
    68283: "The call of Cthulhu"
}

# categories = {
#     11: "children", 12: "children", 16: "children", 55: "children",
#     113: "children", 120: "children", 236: "children",
#     108: "crime", 834: "crime", 863: "crime", 1661: "crime",
#     61262: "crime", 69087: "crime", 70114: "crime",
#     35: "scifi", 36: "scifi", 84: "scifi", 159: "scifi",
#     164: "scifi", 345: "scifi", 68283: "scifi"
# }




def download_corpus(corpus):
    from bookworm import download_book
    for c in corpus.keys():
        filepath = f"{BOOKS_DIR}/{c}.txt"
        
        if not os.path.exists(filepath):
            download_book(c)
     
def tfidf_matrix():
    download_corpus(corpus)  
    texte_corpus = []
    for c in corpus.keys():
        filepath = f"{BOOKS_DIR}/{c}.txt"
        
        with open(filepath, "r", encoding="utf-8") as f:
            content = f.read()
        
        texte_propre = clean_text(content, lower=True)
        words = tokenize(texte_propre, sent=False, punct=True, stop=True)
        words_normalize = normalize(words, use_stem=True)
        
        contenu = " ".join(words_normalize)
        # CATEGORY_WEIGHT = 200
        # contenu = " ".join(words_normalize) + (" " + categories[c]) * CATEGORY_WEIGHT
        texte_corpus.append(contenu)    
    tfidf = TfidfVectorizer(max_df=0.6, min_df=2, ngram_range=(1,2))
    result = tfidf.fit_transform(texte_corpus)
        
    return result
        
            
def similary(book_id):
    result = tfidf_matrix()
    matrice_similar = cosine_similarity(result)
    
    liste_id = list(corpus.keys())
    index_cible = liste_id.index(book_id)
    score = matrice_similar[index_cible]
    
    x = list(zip(score, corpus))
    final = sorted(x, reverse=True)
    
    reco = []
    for score, id_book in final[1:6]:
        title = corpus[id_book]
        reco.append(title)
        
    return reco

def cluster_kmeans(num_clusters = 3):
    result = tfidf_matrix()
    model_kmeans = KMeans(n_clusters=num_clusters, random_state=42)
    
    model_kmeans.fit(result)
    labels = model_kmeans.labels_
    
    clusters = {}
    
    for book_id, cluster_num in zip(corpus.keys(), labels):
        titre = corpus[book_id]
        
        if cluster_num not in clusters:
            clusters[cluster_num] = []
            
        clusters[cluster_num].append(titre)
        
    for cluster_num, liste_titres in sorted(clusters.items()):
        print(f"\n GROUPE {cluster_num + 1} :")
        for titre in liste_titres:
            print(f"  - {titre}")
    return clusters 


def plot_elbow_method():
    result = tfidf_matrix()
    inertias = []
    K_range = range(1, 11) 
    
    for k in K_range:
        modele_kmeans = KMeans(n_clusters=k, random_state=42)
        modele_kmeans.fit(result)
        inertias.append(modele_kmeans.inertia_)
        
    plt.figure(figsize=(8, 5))
    plt.plot(K_range, inertias, marker='o', linestyle='--', color='b')
    
    plt.title("Méthode du Coude pour le clustering des livres")
    plt.xlabel("Nombre de clusters (K)")
    plt.ylabel("Inertie (WCSS)")
    plt.xticks(K_range) 
    plt.grid(True)      
    
    plt.savefig("Diagram/graph_coude.png")
    plt.show()
    
    
def plot_dendrogram():
    result = tfidf_matrix()
    matrice = result.toarray()

    titres = [corpus[book_id] for book_id in corpus.keys()]
    Z = linkage(matrice, method='ward')
    

    plt.figure(figsize=(12, 8))
    plt.title("Clustering Hiérarchique des Livres (Dendrogramme)", fontsize=16)
    plt.ylabel("Distance mathématique (Ward)", fontsize=12)
    
    dendrogram(
        Z,
        labels=titres,
        leaf_rotation=90.,
        color_threshold=1.5 
    )
    
    plt.tight_layout()
    plt.savefig("Diagram/dendrogramme.png")
    plt.show()