from fastapi import FastAPI

from app.api.upload import router as upload_router

app = FastAPI(
    title="AI Document QA API",
    version="1.0"
)

app.include_router(upload_router)

@app.get("/")
def root():
    return {
        "message": "AI Document QA API"
    }