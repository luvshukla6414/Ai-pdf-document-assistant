from fastapi import FastAPI, UploadFile, File, HTTPException
from backend.pdf_processor import extract_text
from backend.text_splitter import split_text
from backend.vector_store import store_chunks
from backend.qa_chain import generate_answer
import shutil
import os

app = FastAPI()

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    if not file.filename:
        raise HTTPException(
            status_code=400,
            detail="Filename is missing."
        )

    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    filename = os.path.basename(file.filename)
    file_path = os.path.join(UPLOAD_DIR, filename)

    if os.path.exists(file_path):
        raise HTTPException(
            status_code=409,
            detail="A file with this name already exists."
        )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    extracted_data = extract_text(file_path)
    chunks = split_text(extracted_data)

    stored_count = store_chunks(chunks, filename)

    return {
        "filename": filename,
        "total_pages": len(extracted_data),
        "total_chunks": len(chunks),
        "stored_chunks": stored_count
    }
@app.post("/ask")
async def ask_question(question: str):

    result = generate_answer(question)

    return result