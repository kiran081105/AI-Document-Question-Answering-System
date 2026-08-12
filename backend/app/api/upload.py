from fastapi import APIRouter, UploadFile, File, HTTPException

from app.services.document_service import save_document

router = APIRouter()

@router.post("/upload")
async def upload_document(file: UploadFile = File(...)):

    if not file.filename.endswith(".pdf"):
        raise HTTPException(
            status_code=400,
            detail="Only PDF files are allowed."
        )

    return save_document(file)