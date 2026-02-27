
from fastapi import FastAPI
from app.services.rag import answer
from app.ingestion.loader import start, get_status

app = FastAPI()

@app.on_event("startup")
def startup():
    start()

@app.get("/")
def root():
    return {"status": "running"}

@app.get("/status")
def status():
    return get_status()

@app.get("/query")
def query(q: str):
    return {"response": answer(q)}
