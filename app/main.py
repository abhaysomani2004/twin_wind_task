from fastapi import FastAPI, UploadFile, File
from app.ingestion.audio import transcribe_audio
from app.ingestion.pdf import extract_pdf_text
from app.ingestion.chunker import chunk_text
from app.retrieval.embeddings import get_embedding
from app.retrieval.vector_store import add_embedding
from app.retrieval.qa import answer_question
import shutil
import os

app = FastAPI()

@app.post("/ingest/audio")
async def ingest_audio(file: UploadFile = File(...)):
    path = f"temp_{file.filename}"
    with open(path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    text = transcribe_audio(path)
    chunks = chunk_text(text)

    for chunk in chunks:
        embedding = get_embedding(chunk)
        add_embedding(embedding, {"content": chunk})

    os.remove(path)
    return {"status": "audio ingested"}

@app.post("/ingest/pdf")
async def ingest_pdf(file: UploadFile = File(...)):
    try:
        path = f"temp_{file.filename}"
        with open(path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        text = extract_pdf_text(path)
        chunks = chunk_text(text)

        for chunk in chunks:
            embedding = get_embedding(chunk)
            add_embedding(embedding, {"content": chunk})

        os.remove(path)
        return {"status": "pdf ingested", "chunks": len(chunks)}

    except Exception as e:
        return {"error": str(e)}


@app.post("/ask")
async def ask(query: str):
    try:
        answer = answer_question(query)
        return {"answer": answer}
    except Exception as e:
        return {"error": str(e)}
