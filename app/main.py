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


# --- Bagian 4: API item website UTS (portofolio proyek) ---

from app.models import Item, Kategori  # noqa: E402


class KategoriIn(BaseModel):
    nama: str = Field(min_length=3, max_length=60)


class KategoriOut(BaseModel):
    id: int
    nama: str


class ItemIn(BaseModel):
    judul: str = Field(min_length=3, max_length=160)
    kategori: str = Field(min_length=3, max_length=60)  # nama kategori
    teknologi: str = Field(min_length=2, max_length=160)
    tahun: int = Field(ge=2000, le=2100)
    tautan: str | None = None
    deskripsi: str | None = None


class ItemOut(BaseModel):
    id: int
    judul: str
    kategori: str
    teknologi: str
    tahun: int
    tautan: str | None = None
    deskripsi: str | None = None


def item_out(item: Item) -> ItemOut:
    return ItemOut(
        id=item.id, judul=item.judul, kategori=item.kategori.nama,
        teknologi=item.teknologi, tahun=item.tahun,
        tautan=item.tautan, deskripsi=item.deskripsi,
    )


def ambil_atau_buat_kategori(db: Session, nama: str) -> Kategori:
    kategori = db.scalar(select(Kategori).where(Kategori.nama == nama))
    if kategori is None:
        kategori = Kategori(nama=nama)
        db.add(kategori)
        db.flush()
    return kategori


@app.get("/kategori", response_model=list[KategoriOut])
def daftar_kategori(db: Session = Depends(get_db)):
    return db.scalars(select(Kategori).order_by(Kategori.nama)).all()


@app.post("/kategori", status_code=201, response_model=KategoriOut)
def tambah_kategori(masuk: KategoriIn, db: Session = Depends(get_db)):
    if db.scalar(select(Kategori).where(Kategori.nama == masuk.nama)):
        raise HTTPException(409, f"Kategori {masuk.nama} sudah ada")
    kategori = Kategori(nama=masuk.nama)
    db.add(kategori)
    db.commit()
    db.refresh(kategori)
    return kategori


@app.get("/item", response_model=list[ItemOut])
def daftar_item(
    kategori: str | None = Query(default=None),
    cari: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    query = select(Item).join(Item.kategori).order_by(Item.judul)
    if kategori is not None:
        query = query.where(Kategori.nama == kategori)
    if cari is not None:
        query = query.where(Item.judul.ilike(f"%{cari}%"))
    return [item_out(i) for i in db.scalars(query).all()]


@app.get("/item/{item_id}", response_model=ItemOut)
def detail_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(404, f"Item {item_id} tidak ditemukan")
    return item_out(item)


@app.post("/item", status_code=201, response_model=ItemOut)
def tambah_item(masuk: ItemIn, db: Session = Depends(get_db)):
    kategori = ambil_atau_buat_kategori(db, masuk.kategori)
    item = Item(
        judul=masuk.judul, kategori=kategori, teknologi=masuk.teknologi,
        tahun=masuk.tahun, tautan=masuk.tautan, deskripsi=masuk.deskripsi,
    )
    db.add(item)
    db.commit()
    db.refresh(item)
    return item_out(item)


@app.put("/item/{item_id}", response_model=ItemOut)
def ubah_item(item_id: int, masuk: ItemIn, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(404, f"Item {item_id} tidak ditemukan")
    item.judul = masuk.judul
    item.kategori = ambil_atau_buat_kategori(db, masuk.kategori)
    item.teknologi = masuk.teknologi
    item.tahun = masuk.tahun
    item.tautan = masuk.tautan
    item.deskripsi = masuk.deskripsi
    db.commit()
    db.refresh(item)
    return item_out(item)


@app.delete("/item/{item_id}", status_code=204)
def hapus_item(item_id: int, db: Session = Depends(get_db)):
    item = db.get(Item, item_id)
    if item is None:
        raise HTTPException(404, f"Item {item_id} tidak ditemukan")
    db.delete(item)
    db.commit()
    return Response(status_code=204)
