from datetime import datetime
from pydantic import BaseModel, ConfigDict

class DocumentRead(BaseModel):
  model_config = ConfigDict(from_attributes=True)

  id: int
  title: str
  description: str | None
  filename: str
  content_type: str
  size_bytes: int
  created_at: datetime
  updated_at: datetime

class DocumentCreate(BaseModel):
  model_config = ConfigDict(from_attributes=True)

  title: str
  description: str | None