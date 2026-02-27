
import faiss, numpy as np
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
index = faiss.IndexFlatL2(384)
docs = []

def embed(t):
    return model.encode(t).tolist()

def add(doc):
    vec = np.array([embed(doc["content"])]).astype("float32")
    index.add(vec)
    docs.append(doc)

def search(q, k=5):
    if not docs:
        return []
    vec = np.array([embed(q)]).astype("float32")
    D, I = index.search(vec, k)
    return [docs[i] for i in I[0] if i < len(docs)]
