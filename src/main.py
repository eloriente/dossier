from fastapi import FastAPI
from src.modules.documents.router import router as documents_router

app = FastAPI(title="Dossier")

app.include_router(documents_router)

@app.get("/health")
def health():
    return {"status": "ok"}