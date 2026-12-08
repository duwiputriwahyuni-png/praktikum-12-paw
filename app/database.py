"""Koneksi SQLAlchemy ke PostgreSQL.

Password hanya dibaca dari .env (DATABASE_URL), tidak ditulis di kode
dan berkas .env tidak di-commit ke GitHub.
"""

import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import DeclarativeBase, Session

load_dotenv()

engine = create_engine(os.environ["DATABASE_URL"])


class Base(DeclarativeBase):
    pass


def get_db():
    """Dependency FastAPI: buka satu Session per request, tutup sesudahnya."""
    db = Session(engine)
    try:
        yield db
    finally:
        db.close()
