# Install first: pip install scikit-learn
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

# Sample corpus (collection of documents)
documents = [
    "Python is a programming language",
    "Java and Python are both popular programming language",
    "Artificial Intelligence and Machine Learning use Python",
    "C language is mainly used for system programming"
]

# Take query input from the user
query = input("Enter your search query:")

# Add the query to the corpus temporarily
corpus = documents + [query]

# Convert to TF-IDF vectors
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(corpus)

# Compute cosine similarity between query and documents
similarity_scores = cosine_similarity(tfidf_matrix[-1], tfidf_matrix[:-1]).flatten()

# Rank documents by similarity
ranked_indices = similarity_scores.argsort()[::-1]

# Display results
print("\nTop matching documents:\n")
for idx in ranked_indices:
    print(f"Score: {similarity_scores[idx]:4f} | Document: {documents[idx]}")
