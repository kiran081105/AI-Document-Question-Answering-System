import os
import shutil
from uuid import uuid4
from app.services.vector_service import (
    delete_document_from_vector_store
)

from fastapi import HTTPException, UploadFile

from app.database import SessionLocal
from app.models import Document

from app.services.pdf_service import extract_text_from_pdf
from app.services.chunk_service import create_chunks
from app.services.embedding_service import generate_embeddings 
from app.services.vector_service import add_to_vector_store


UPLOAD_DIR = "uploads"

os.makedirs(
    UPLOAD_DIR,
    exist_ok=True
)


def save_document(file: UploadFile):

    # --------------------------------
    # 1. Save the uploaded PDF
    # --------------------------------

    extension = os.path.splitext(
        file.filename
    )[1]

    unique_name = f"{uuid4()}{extension}"

    file_path = os.path.join(
        UPLOAD_DIR,
        unique_name
    )

    with open(
        file_path,
        "wb"
    ) as buffer:

        shutil.copyfileobj(
            file.file,
            buffer
        )


    # --------------------------------
    # 2. Create database session
    # --------------------------------

    db = SessionLocal()


    try:

        # --------------------------------
        # 3. Create Document record
        # --------------------------------

        document = Document(
            filename=file.filename,
            file_path=file_path,
            status="processing"
        )

        db.add(document)

        db.commit()

        db.refresh(document)


        # --------------------------------
        # 4. Extract PDF text
        # --------------------------------

        pages, page_count = extract_text_from_pdf(
            file_path
        )


        # --------------------------------
        # 5. Create chunks
        # --------------------------------

        chunks = create_chunks(
            pages
        )


        # --------------------------------
        # 6. Create embeddings
        # --------------------------------

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = generate_embeddings(
            texts
        )


        # --------------------------------
        # 7. Create FAISS metadata
        # --------------------------------

        metadata = []

        for index, chunk in enumerate(chunks):

            metadata.append({
                "document_id": document.id,
                "filename": file.filename,
                "page_number": chunk["page_number"],
                "chunk_index": index,
                "text": chunk["text"]
            })


        # --------------------------------
        # 8. Add vectors to FAISS
        # --------------------------------

        add_to_vector_store(
            embeddings,
            metadata
        )


        # --------------------------------
        # 9. Update database
        # --------------------------------

        document.page_count = page_count

        document.chunk_count = len(chunks)

        document.status = "completed"

        db.commit()

        db.refresh(document)


        # --------------------------------
        # 10. Return response
        # --------------------------------

        return {
            "document_id": document.id,
            "original_name": document.filename,
            "page_count": document.page_count,
            "chunk_count": document.chunk_count,
            "status": document.status
        }


    except Exception as error:

        # --------------------------------
        # Mark document as failed
        # --------------------------------

        if document:
            document.status = "failed"
            db.commit()

        raise error


    finally:

        db.close()

def delete_document(
    document_id,
    file_path
):

    # Delete vectors and metadata

    vector_result = delete_document_from_vector_store(
        document_id
    )

    # Delete physical PDF

    if os.path.exists(file_path):

        os.remove(file_path)

    return {
        "document_id": document_id,
        "deleted_vectors": vector_result[
            "deleted_vectors"
        ],
        "message": "Document deleted successfully."
    }