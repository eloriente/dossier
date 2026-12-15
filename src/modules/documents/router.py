from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from src.core.schemas import ApiResponse
from src.core.database import get_db
from src.modules.documents.schemas import DocumentRead
from src.modules.documents import service

router = APIRouter(prefix="/documents", tags=["documents"])

@router.get("", response_model=ApiResponse[list[DocumentRead]])
def list_documents(db: Session = Depends(get_db)):
  return ApiResponse(data=service.list_documents(db))