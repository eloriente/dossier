from sqlalchemy.orm import Session
from sqlalchemy import select
from src.modules.documents.models import Document

def list_documents(db: Session) -> list[Document]:
  return list(db.scalars(select(Document).order_by(Document.id)))