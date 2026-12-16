import shutil
import uuid
from pathlib import Path

from fastapi import UploadFile
from sqlalchemy import select
from sqlalchemy.orm import Session

from src.core.config import settings
from src.modules.documents.models import Document
from src.modules.documents.schemas import DocumentCreate

def list_documents(db: Session) -> list[Document]:
  return list(db.scalars(select(Document).order_by(Document.id)))

def get_document(db: Session, document_id: int) -> Document | None:
  return db.get(Document, document_id)

def create_document(db: Session, data: DocumentCreate, file: UploadFile) -> Document:
  storage_dir = Path(settings.storage_path)
  storage_dir.mkdir(parents=True, exist_ok=True)

  original_name = file.filename or "document"
  storage_name = f"{uuid.uuid4()}{Path(original_name).suffix.lower()}"
  destination = storage_dir / storage_name

  try:
    with destination.open("wb") as out:
      shutil.copyfileobj(file.file, out)

    document = Document(
      title=data.title,
      description=data.description,
      filename=original_name,
      storage_path=storage_name,
      content_type=file.content_type or "application/octet-stream",
      size_bytes=destination.stat().st_size,
    )
    db.add(document)
    db.commit()
    db.refresh(document)
  except Exception:
    db.rollback()
    destination.unlink(missing_ok=True)
    raise

  return document