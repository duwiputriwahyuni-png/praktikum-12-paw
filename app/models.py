"""Model SQLAlchemy: tabel PostgreSQL menjadi class Python."""

from sqlalchemy import CheckConstraint, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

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


class Kategori(Base):
    __tablename__ = "kategori"

    id: Mapped[int] = mapped_column(primary_key=True)
    nama: Mapped[str] = mapped_column(String(60), unique=True, nullable=False)

    items: Mapped[list["Item"]] = relationship(back_populates="kategori")

    def __repr__(self) -> str:
        return f"Kategori(nama={self.nama!r})"


class Item(Base):
    """Item koleksi website UTS: satu proyek portofolio."""

    __tablename__ = "item"
    __table_args__ = (CheckConstraint("tahun BETWEEN 2000 AND 2100"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    judul: Mapped[str] = mapped_column(String(160), nullable=False)
    kategori_id: Mapped[int] = mapped_column(
        ForeignKey("kategori.id", ondelete="RESTRICT"), nullable=False
    )
    teknologi: Mapped[str] = mapped_column(String(160), nullable=False)
    tahun: Mapped[int] = mapped_column(nullable=False)
    tautan: Mapped[str | None] = mapped_column(Text, nullable=True)
    deskripsi: Mapped[str | None] = mapped_column(Text, nullable=True)

    kategori: Mapped[Kategori] = relationship(back_populates="items")

    def __repr__(self) -> str:
        return f"Item(judul={self.judul!r}, tahun={self.tahun})"
