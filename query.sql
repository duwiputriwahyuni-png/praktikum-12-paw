-- Praktikum 12: Basis Data PostgreSQL
-- Nama: Duwi Putri Wahyuni, NIM: 124140049 (A = 9, B = 4)

-- Bagian 1 Soal 1: buat basis data krs_124140049, jalankan schema.sql dan seed.sql
-- (dijalankan dari terminal)
--   createdb krs_124140049
--   psql -d krs_124140049 -f schema.sql
--   psql -d krs_124140049 -f seed.sql
-- schema.sql membuat tabel mahasiswa, matkul, dan krs;
-- seed.sql mengisi 3 mahasiswa, 5 mata kuliah, dan 6 baris KRS semester 3.

-- Bagian 1 Soal 2: tambahkan diri sendiri, ambil tiga mata kuliah semester 3
INSERT INTO mahasiswa (nim, nama) VALUES ('124140049', 'Duwi Putri Wahyuni');
INSERT INTO krs (mahasiswa_id, matkul_id, semester)
SELECT m.id, mk.id, 3
FROM mahasiswa m, matkul mk
WHERE m.nim = '124140049'
  AND mk.kode IN ('IF25-22014', 'IF25-21012', 'IF25-22017');

-- Bagian 1 Soal 3: KRS lengkap semester 3, JOIN tiga tabel
SELECT m.nama AS mahasiswa, mk.kode, mk.nama AS mata_kuliah, mk.sks, k.semester
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
WHERE k.semester = 3
ORDER BY m.nama, mk.nama;

-- Bagian 1 Soal 4: total SKS per mahasiswa di atas 6, GROUP BY dan HAVING
SELECT m.nama AS mahasiswa, SUM(mk.sks) AS total_sks
FROM krs k
JOIN mahasiswa m ON m.id = k.mahasiswa_id
JOIN matkul mk ON mk.id = k.matkul_id
GROUP BY m.id, m.nama
HAVING SUM(mk.sks) > 6
ORDER BY total_sks DESC, m.nama;
