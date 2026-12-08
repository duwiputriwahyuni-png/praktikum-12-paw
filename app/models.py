"""Model SQLAlchemy: tabel PostgreSQL menjadi class Python."""

from sqlalchemy import CheckConstraint, String, Text
from sqlalchemy.orm import Mapped, mapped_column

from app.database import Base


class Matkul(Base):
    __tablename__ = "matkul"
    __table_args__ = (CheckConstraint("sks BETWEEN 1 AND 6"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    kode: Mapped[str] = mapped_column(String(12), unique=True, nullable=False)
    nama: Mapped[str] = mapped_column(nullable=False)
    sks: Mapped[int] = mapped_column(nullable=False)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    def __repr__(self) -> str:
        return f"Matkul(kode={self.kode!r}, nama={self.nama!r}, sks={self.sks})"
