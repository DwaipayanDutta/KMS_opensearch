
from app.services.search import search

def answer(q):
    docs = search(q)
    context = "\n".join([d["content"] for d in docs])
    return context[:500]
