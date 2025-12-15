import faiss
import numpy as np

index = faiss.IndexFlatL2(1536)
documents = []

def add_embedding(embedding, metadata):
    vector = np.array([embedding]).astype("float32")
    index.add(vector)
    documents.append(metadata)

def search(query_embedding, top_k=5):
    q = np.array([query_embedding]).astype("float32")
    distances, indices = index.search(q, top_k)
    return [documents[i] for i in indices[0]]
