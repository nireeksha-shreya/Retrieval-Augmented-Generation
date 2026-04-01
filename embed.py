import chromadb
import pandas as pd
from sentence_transformers import SentenceTransformer

# Load embedding model
model = SentenceTransformer('all-MiniLM-L6-v2')

# Load reviews
df = pd.read_csv("data/reviews.csv")

# Persistent Chroma DB
client = chromadb.PersistentClient(path="db")

collection = client.get_or_create_collection("reviews")

# Store embeddings
for i, review in enumerate(df["review"]):
    embedding = model.encode(review).tolist()

    collection.add(
        documents=[review],
        embeddings=[embedding],
        ids=[str(i)]
    )

print("Embeddings stored successfully!")