from typing import Optional

from fastapi import APIRouter
from pydantic import BaseModel

from app.services.rag_service import answer_question
from app.services.vector_service import (
    load_vector_store,
    search_vector_store
)


router = APIRouter()


class QuestionRequest(BaseModel):

    question: str

    document_id: Optional[int] = None

    chat_history: Optional[list] = []


@router.post("/ask")
def ask_question(request: QuestionRequest):

    index, metadata = load_vector_store()

    if index is None:
        return {
            "answer": "No documents are available.",
            "sources": []
        }

    class VectorStore:

        def search(
            self,
            query_embedding,
            top_k=8,
            document_id=None
        ):

            return search_vector_store(
                query_embedding=query_embedding,
                index=index,
                metadata=metadata,
                top_k=top_k,
                document_id=document_id
            )

    vector_store = VectorStore()

    return answer_question(
        question=request.question,
        vector_store=vector_store,
        document_id=request.document_id
    )