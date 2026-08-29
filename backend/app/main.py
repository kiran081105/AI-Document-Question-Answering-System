from fastapi import FastAPI
from pydantic.v1 import BaseModel
from .database import Base, engine
from .models import Document
from app.api.ask import router as ask_router
from app.api.documents import router as documents_router
from fastapi.middleware.cors import CORSMiddleware

from app.api.upload import router as upload_router

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Document QA API",
    version="1.0"
)
app.add_middleware(
    CORSMiddleware,

    allow_origins=[
        "http://localhost:5173",
        "http://127.0.0.1:5173"
    ],

    allow_credentials=True,

    allow_methods=["*"],

    allow_headers=["*"],
)  

app.include_router(upload_router)
app.include_router(ask_router)
app.include_router(documents_router)

@app.get("/")
def root():
    return {
        "message": "AI Document QA API"
    }

