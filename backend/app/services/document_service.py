import os
import shutil
from uuid import uuid4

from fastapi import UploadFile

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import create_chunks

UPLOAD_DIR = "uploads"

os.makedirs(UPLOAD_DIR, exist_ok=True)


def save_document(file: UploadFile):

    extension = os.path.splitext(file.filename)[1]

    unique_name = f"{uuid4()}{extension}"

    file_path = os.path.join(UPLOAD_DIR, unique_name)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    pages = extract_text_from_pdf(file_path)
    chunks = create_chunks(pages)

    return {
        "document_id": unique_name,
        "original_name": file.filename,
        "page_count": len(pages),
        "chunk_count": len(chunks),
        "chunks": chunks
    } 
    
