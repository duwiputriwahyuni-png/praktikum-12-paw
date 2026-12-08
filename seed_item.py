"""Isi kategori dan item dari data koleksi website UTS (koleksi.json)."""

import json
import pathlib

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Item, Kategori

DATA = pathlib.Path(__file__).parent / "data" / "koleksi.json"

with Session(engine) as db:
    for baris in json.loads(DATA.read_text()):
        kategori = db.scalar(
            select(Kategori).where(Kategori.nama == baris["kategori"]))
        if kategori is None:
            kategori = Kategori(nama=baris["kategori"])
            db.add(kategori)
            db.flush()
        ada = db.scalar(select(Item).where(Item.judul == baris["judul"]))
        if ada is None:
            db.add(Item(
                judul=baris["judul"], kategori=kategori,
                teknologi=baris["teknologi"], tahun=int(baris["tahun"]),
                tautan=baris.get("tautan"),
            ))
    db.commit()
    print("kategori:", len(db.scalars(select(Kategori)).all()),
          "item:", len(db.scalars(select(Item)).all()))
