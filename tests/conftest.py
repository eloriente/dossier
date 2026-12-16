import os

os.environ.setdefault("DB_USER", "test")
os.environ.setdefault("DB_PASSWORD", "test")
os.environ.setdefault("DB_DATABASE_NAME", "test")
os.environ.setdefault("STORAGE_PATH", "/tmp/dossier-test")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from src.core.config import settings
from src.core.database import Base, get_db
from src.main import app

@pytest.fixture
def db():
  engine = create_engine(
    "sqlite://",
    connect_args={"check_same_thread": False},
    poolclass=StaticPool
  )
  Base.metadata.create_all(engine)
  session = sessionmaker(bind=engine)()
  try:
    yield session
  finally:
    session.close()
    engine.dispose()

@pytest.fixture
def client(db, tmp_path, monkeypatch):
  monkeypatch.setattr(settings, "storage_path", str(tmp_path))
  app.dependency_overrides[get_db] = lambda: db
  yield TestClient(app)
  app.dependency_overrides.clear()
