# Praktikum 12 PAW — Basis Data PostgreSQL

IF25-22014 Pengembangan Aplikasi Web · Teknik Informatika, Institut Teknologi Sumatera

- Nama: Duwi Putri Wahyuni
- NIM: 124140049 (A = 9, B = 4)
- Tema UTS: Portofolio proyek (referensi: https://github.com/duwiputrii/uts-paw)

Praktikum ini memindahkan data dari list Python (P11) dan localStorage
(website UTS) ke PostgreSQL: query SQL, SQLAlchemy, migrasi Alembic,
API FastAPI, lalu website UTS memakai fetch ke API.

## Menjalankan

```bash
createdb krs_124140049
psql -d krs_124140049 -f schema.sql
psql -d krs_124140049 -f seed.sql
cp .env.example .env   # isi DATABASE_URL, jangan commit .env
pip install -r requirements.txt
alembic upgrade head
fastapi dev app/main.py
```

Dokumentasi API: http://localhost:8000/docs
