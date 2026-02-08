import pickle
import pandas as pd
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

# Load ML model and article data
with open("ml_model/tfidf_vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("ml_model/article_vectors.pkl", "rb") as f:
    tfidf_matrix = pickle.load(f)

articles = pd.read_csv("ml_model/articles_metadata.csv")  # metadata CSV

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
            "url": articles.loc[i, "url"]
        }
        results.append(article)
    return results
