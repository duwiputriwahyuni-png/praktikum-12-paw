"""Bukti data permanen: tambah lewat API, server dimatikan dan
dinyalakan lagi (TestClient baru), data masih ada karena di PostgreSQL."""

from fastapi.testclient import TestClient

from app.main import app

KODE = "IF25-22030"


def test_data_masih_ada_setelah_restart():
    with TestClient(app) as client:  # server menyala pertama
        r = client.post("/matkul", json={
            "kode": KODE, "nama": "Basis Data Lanjut", "sks": 3,
            "deskripsi": "Ditambah lewat /docs untuk bukti restart",
        })
        assert r.status_code in (201, 409)  # 409 bila sudah pernah ditambah

    with TestClient(app) as client:  # server dimatikan, lalu menyala lagi
        r = client.get(f"/matkul/{KODE}")
        assert r.status_code == 200
        assert r.json()["nama"] == "Basis Data Lanjut"
