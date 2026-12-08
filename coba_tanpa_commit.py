"""Percobaan tanpa db.commit(): data tidak tersimpan permanen.

Tanpa commit, transaksi dibatalkan (rollback) saat Session ditutup,
sehingga mata kuliah baru hilang dan tidak muncul pada jalankan berikutnya.
Bandingkan dengan tambah_matkul.py yang memakai db.commit().
"""

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database import engine
from app.models import Matkul

KODE = "IF25-22021"

with Session(engine) as db:
    if db.scalar(select(Matkul).where(Matkul.kode == KODE)) is None:
        db.add(Matkul(kode=KODE, nama="Sistem Operasi", sks=3))
        db.flush()  # terkirim ke basis data, tetapi belum permanen
        print("di dalam transaksi:", db.scalar(
            select(Matkul).where(Matkul.kode == KODE)))
    # db.commit() sengaja tidak dipanggil

with Session(engine) as db:
    hasil = db.scalar(select(Matkul).where(Matkul.kode == KODE))
    print("setelah Session ditutup tanpa commit:", hasil)
