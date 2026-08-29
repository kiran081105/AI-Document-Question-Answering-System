from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import SessionLocal
from app.models import Document


router = APIRouter()


def get_db():
    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# --------------------------------
# GET ALL DOCUMENTS
# --------------------------------

@router.get("/documents")
def get_documents(
    db: Session = Depends(get_db)
):

    documents = (
        db.query(Document)
        .order_by(Document.id.desc())
        .all()
    )

    return [
        {
            "document_id": document.id,
            "filename": document.filename,
            "page_count": document.page_count,
            "chunk_count": document.chunk_count,
            "status": document.status,
            "upload_date": document.upload_date
        }
        for document in documents
    ]


# --------------------------------
# GET ONE DOCUMENT
# --------------------------------

@router.get("/documents/{document_id}")
def get_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = (
        db.query(Document)
        .filter(Document.id == document_id)
        .first()
    )

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    return {
        "document_id": document.id,
        "filename": document.filename,
        "file_path": document.file_path,
        "page_count": document.page_count,
        "chunk_count": document.chunk_count,
        "status": document.status,
        "upload_date": document.upload_date
    }


# --------------------------------
# DELETE DOCUMENT
# --------------------------------

@router.delete("/documents/{document_id}")
def delete_document(
    document_id: int,
    db: Session = Depends(get_db)
):

    document = (
        db.query(Document)
        .filter(Document.id == document_id)
        .first()
    )

    if document is None:

        raise HTTPException(
            status_code=404,
            detail="Document not found."
        )

    db.delete(document)

    db.commit()

    return {
        "message": "Document deleted successfully.",
        "document_id": document_id
    }