# Rancangan Tabel Website UTS — Portofolio Proyek

Tema UTS: portofolio proyek. Referensi: https://github.com/duwiputrii/uts-paw
Data koleksi proyek yang semula di `localStorage` dipindah ke PostgreSQL
dalam dua tabel yang berhubungan: satu kategori punya banyak item proyek.

## Tabel `kategori`

| Kolom | Tipe | Constraint | Keterangan |
|---|---|---|---|
| id | SERIAL | PRIMARY KEY | identitas kategori |
| nama | VARCHAR(60) | UNIQUE, NOT NULL | contoh: Produktivitas, Kuliner, Keuangan |

## Tabel `item`

| Kolom | Tipe | Constraint | Keterangan |
|---|---|---|---|
| id | SERIAL | PRIMARY KEY | identitas proyek |
| judul | VARCHAR(160) | NOT NULL | judul proyek |
| kategori_id | INTEGER | NOT NULL, REFERENCES kategori(id) ON DELETE RESTRICT | kategori proyek |
| teknologi | VARCHAR(160) | NOT NULL | contoh: React, Node.js |
| tahun | INTEGER | NOT NULL, CHECK (tahun BETWEEN 2000 AND 2100) | tahun proyek dibuat |
| tautan | TEXT | NULL | tautan repositori/demo proyek |
| deskripsi | TEXT | NULL | keterangan singkat proyek |

## Diagram

```
kategori (1) ----< (banyak) item
  id  PK                   id            PK
  nama UQ                  judul
                           kategori_id   FK -> kategori.id
                           teknologi
                           tahun
                           tautan
                           deskripsi
```

Alasan: nama kategori tidak diulang di setiap item (cukup kategori_id),
sehingga mengganti nama kategori cukup di satu baris dan tidak ada
kategori yang tertulis berbeda-beda. ON DELETE RESTRICT mencegah
kategori terhapus selama masih dipakai item.
