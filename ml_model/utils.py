import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Load the trained TF-IDF vectorizer
with open(os.path.join(BASE_DIR, "ml_model", "tfidf_vectorizer.pkl"), "rb") as f:
    vectorizer = pickle.load(f)

# Load the TF-IDF matrix
with open(os.path.join(BASE_DIR, "ml_model", "article_vectors.pkl"), "rb") as f:
    tfidf_matrix = pickle.load(f)

# Load article metadata CSV
# Make sure you exported a CSV from your Colab ML data: title, url (optional)
articles = pd.read_csv(os.path.join(BASE_DIR, "ml_model", "articles_metadata.csv"))

# Search function
def search_articles(query, top_n=10):
    query_vec = vectorizer.transform([query])
    scores = cosine_similarity(query_vec, tfidf_matrix)
    top_indices = np.argsort(scores[0])[-top_n:][::-1]

    results = []
    for i in top_indices:
        i = int(i)
        article = {
            "title": articles.loc[i, "title"],
            "url": articles.loc[i, "url"] if "url" in articles.columns else "#"
        }
        results.append(article)
    return results
