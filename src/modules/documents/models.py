from datetime import datetime
from src.core.database import Base
from sqlalchemy import String, Text, DateTime, func
from sqlalchemy.orm import Mapped, mapped_column

class Document(Base):
  __tablename__="documents"

  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(255), index=True)
  description: Mapped[str | None] = mapped_column(Text)
  filename: Mapped[str] = mapped_column(String(255))
  created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True), server_default=func.now()
  )
  updated_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True), server_default=func.now(), onupdate=func.now()
  )