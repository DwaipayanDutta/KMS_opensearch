
import os, threading
from pypdf import PdfReader
from app.services.search import add

status = {"running": False, "files": 0}

def chunk(text, size=500, overlap=100):
    chunks = []
    i = 0
    while i < len(text):
        chunks.append(text[i:i+size])
        i += size - overlap
    return chunks

def _run():
    global status
    status = {"running": True, "files": 0}

    for f in os.listdir("data"):
        if f.endswith(".pdf"):
            path = os.path.join("data", f)
            try:
                reader = PdfReader(path)
                text = ""
                for p in reader.pages:
                    text += p.extract_text() or ""

                for i, c in enumerate(chunk(text)):
                    add({"id": f"{f}_{i}", "content": c, "source": f})

                status["files"] += 1
            except Exception as e:
                print("Error:", e)

    status["running"] = False

def start():
    threading.Thread(target=_run, daemon=True).start()

def get_status():
    return status
