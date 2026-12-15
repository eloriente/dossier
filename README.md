# Dossier

Document management API. It lets you upload PDF documents and retrieve them: metadata is stored in PostgreSQL and files are stored on local disk.

## Stack

- Python 3.12 and [uv](https://docs.astral.sh/uv/)
- FastAPI
- SQLAlchemy 2.x and Alembic (migrations)
- PostgreSQL 17 (Docker Compose) with `psycopg` 3
- pydantic-settings for configuration

## Getting started

1. Copy the environment template and fill it in:

   ```bash
   cp .env.example .env
   ```

   | Variable | Description |
   |---|---|
   | `DB_USER`, `DB_PASSWORD`, `DB_DATABASE_NAME` | Database credentials and name |
   | `DB_HOST`, `DB_PORT` | PostgreSQL host and port (default `localhost` and `5432`) |
   | `STORAGE_PATH` | Folder where uploaded files are stored |

2. Start the database:

   ```bash
   docker compose up -d db
   ```

3. Install dependencies and apply migrations:

   ```bash
   uv sync
   uv run alembic upgrade head
   ```

4. Run the API:

   ```bash
   uv run fastapi dev src/main.py
   ```

The API is available at `http://localhost:8000` and the interactive docs at `http://localhost:8000/docs`.

## Endpoints

| Method | Path | Description |
|---|---|---|
| `GET` | `/health` | Service status |
| `GET` | `/documents` | List documents |
| `POST` | `/documents` | Upload a PDF (`multipart/form-data`: `title`, `description`, `file`) |

`/documents` responses are wrapped in `{ "data": ..., "statusCode": ..., "message": ... }`.

## Project structure

```
src/
├── main.py                 # FastAPI app and router registration
├── core/
│   ├── config.py           # Settings (environment variables)
│   ├── database.py         # SQLAlchemy engine, session and Base
│   └── schemas.py          # ApiResponse
└── modules/
    └── documents/
        ├── models.py       # SQLAlchemy table
        ├── schemas.py      # Pydantic input and output models
        ├── service.py      # Business logic and data access
        └── router.py       # HTTP endpoints
migrations/                 # Alembic migrations
storage/                    # Uploaded files (ignored by Git)
```

## Migrations

```bash
uv run alembic revision --autogenerate -m "description"
uv run alembic upgrade head
```

New models must be imported in `migrations/env.py` so Alembic can detect them.
