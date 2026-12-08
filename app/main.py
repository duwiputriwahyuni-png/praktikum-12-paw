"""API KRS dengan PostgreSQL: list Python P11 diganti basis data."""

from fastapi import Depends, FastAPI, HTTPException, Query, Response
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import Matkul

app = FastAPI(title="API KRS dengan PostgreSQL")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)


class MatkulIn(BaseModel):
    kode: str = Field(pattern=r"^IF\d{2}-\d{5}$", examples=["IF25-22014"])
    nama: str = Field(min_length=3)
    sks: int = Field(ge=1, le=6)
    deskripsi: str | None = None


class MatkulOut(BaseModel):
    kode: str
    nama: str
    sks: int
    deskripsi: str | None = None


def cari(db: Session, kode: str) -> Matkul | None:
    return db.scalar(select(Matkul).where(Matkul.kode == kode))


@app.get("/")
def beranda():
    return {"pesan": "API KRS dengan PostgreSQL berjalan"}


@app.get("/matkul", response_model=list[MatkulOut])
def daftar_matkul(
    sks: int | None = Query(default=None),
    batas: int = Query(default=14, ge=1),  # 5 + A, A = 9
    db: Session = Depends(get_db),
):
    query = select(Matkul).order_by(Matkul.nama).limit(batas)
    if sks is not None:
        query = query.where(Matkul.sks == sks)
    return db.scalars(query).all()


@app.get("/matkul/{kode}", response_model=MatkulOut)
def detail_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari(db, kode)
    if matkul is None:
        raise HTTPException(404, f"Mata kuliah {kode} tidak ditemukan")
    return matkul


@app.post("/matkul", status_code=201, response_model=MatkulOut)
def tambah_matkul(masuk: MatkulIn, db: Session = Depends(get_db)):
    if cari(db, masuk.kode) is not None:
        raise HTTPException(409, f"Kode {masuk.kode} sudah ada")
    matkul = Matkul(**masuk.model_dump())
    db.add(matkul)
    db.commit()
    db.refresh(matkul)
    return matkul


@app.put("/matkul/{kode}", response_model=MatkulOut)
def ubah_matkul(kode: str, masuk: MatkulIn, db: Session = Depends(get_db)):
    matkul = cari(db, kode)
    if matkul is None:
        raise HTTPException(404, f"Mata kuliah {kode} tidak ditemukan")
    if masuk.kode != kode and cari(db, masuk.kode) is not None:
        raise HTTPException(409, f"Kode {masuk.kode} sudah ada")
    for kolom, nilai in masuk.model_dump().items():
        setattr(matkul, kolom, nilai)
    db.commit()
    db.refresh(matkul)
    return matkul


@app.delete("/matkul/{kode}", status_code=204)
def hapus_matkul(kode: str, db: Session = Depends(get_db)):
    matkul = cari(db, kode)
    if matkul is None:
        raise HTTPException(404, f"Mata kuliah {kode} tidak ditemukan")
    db.delete(matkul)
    db.commit()
    return Response(status_code=204)
