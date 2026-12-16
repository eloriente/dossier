from typing import Annotated

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, Path
from sqlalchemy.orm import Session
from src.core.schemas import ApiResponse
from src.core.database import get_db
from src.modules.documents.schemas import DocumentRead, DocumentCreate
from src.modules.documents import service

router = APIRouter(prefix="/documents", tags=["documents"])

MAX_SIZE_BYTES = 20 * 1024 * 1024 

@router.get("", response_model=ApiResponse[list[DocumentRead]])
def list_documents(db: Session = Depends(get_db)):
  return ApiResponse(data=service.list_documents(db))

@router.get("/{document_id}", response_model=ApiResponse[DocumentRead])
def get_document(
  document_id: Annotated[int, Path(title="The ID of the item to get")],
  db: Session = Depends(get_db),
):
  document = service.get_document(db, document_id)
  if document is None:
    raise HTTPException(status_code=404, detail="Document not found")
  return ApiResponse(data=document)
  

@router.post("", response_model=ApiResponse[DocumentRead], status_code=201)
def create_document(
  title: Annotated[str, Form()],
  file: Annotated[UploadFile, File()],
  db: Annotated[Session, Depends(get_db)],
  description: Annotated[str | None, Form()] = None,
):
  if file.content_type != "application/pdf":
    raise HTTPException(status_code=415, detail="Only PDF files are allowed")
  if file.size is not None and file.size > MAX_SIZE_BYTES:
    raise HTTPException(status_code=413, detail="File too large")

  data = DocumentCreate(title=title, description=description)
  document = service.create_document(db, data, file)
  return ApiResponse(data=document, statusCode=201)