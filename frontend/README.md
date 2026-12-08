# Frontend Website UTS memakai API

`KoleksiProvider.jsx` di folder ini menggantikan versi `localStorage`
pada website UTS (https://github.com/duwiputrii/uts-paw,
`app/src/context/KoleksiProvider.jsx`):

- daftar proyek: `fetch("http://localhost:8000/item")`
- tambah proyek: `POST /item`
- hapus proyek: `DELETE /item/{id}`

Salin berkas ini ke `app/src/context/` pada proyek UTS, jalankan API
(`fastapi dev app/main.py`) dan website (`npm run dev`). Data tersimpan
di PostgreSQL, jadi tidak hilang saat halaman di-refresh dan koleksi
yang sama terlihat dari laptop lain.
