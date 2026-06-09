from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import shutil
import os
from app.config import settings
from app.rag.ingestor import ingest_file

app = FastAPI(title="Astra", version="0.1.0")

app.mount("/static", StaticFiles(directory="frontend"), name="static")

DATA_DIR = "data/documents"

@app.get("/")
async def root():
    return FileResponse("frontend/index.html")

@app.get("/health")
async def health():
    return {
        "status": "ok",
        "llm_model": settings.llm_model,
        "embed_model": settings.embed_model,
        "chroma_host": settings.chroma_host,
    }

@app.post("/ingest")
async def ingest(file: UploadFile = File(...)):
    allowed = {".pdf", ".txt"}
    ext = os.path.splitext(file.filename)[1].lower()
    if ext not in allowed:
        raise HTTPException(status_code=400, detail="Only .pdf and .txt files supported")

    save_path = os.path.join(DATA_DIR, file.filename)
    with open(save_path, "wb") as f:
        shutil.copyfileobj(file.file, f)

    chunk_count = ingest_file(save_path)
    return {"filename": file.filename, "chunks_stored": chunk_count}