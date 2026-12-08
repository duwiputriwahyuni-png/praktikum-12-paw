"""Tambahkan satu mata kuliah lalu commit; aman dijalankan dua kali.

Jalankan dua kali: kali pertama data ditambah dan di-commit ke PostgreSQL,
kali kedua kode yang sama sudah ada sehingga tidak ditambah lagi.
Data tetap ada setelah program berhenti karena tersimpan permanen di
basis data, bukan di memori program.
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

KODE = "IF25-22020"

with Session(engine) as db:
    ada = db.scalar(select(Matkul).where(Matkul.kode == KODE))
    if ada is None:
        db.add(Matkul(kode=KODE, nama="Kecerdasan Buatan", sks=3))
        db.commit()
        print(f"{KODE} ditambahkan dan di-commit")
    else:
        print(f"{KODE} sudah ada di basis data: {ada.nama}")
