import { useEffect, useState } from 'react'
import { KoleksiContext } from './koleksiContext.js'

// Website UTS tidak lagi memakai localStorage: data koleksi proyek
// dibaca dan diubah lewat API FastAPI yang terhubung ke PostgreSQL,
// sehingga koleksi yang sama terlihat dari laptop mana pun.
const API = 'http://localhost:8000'

export function KoleksiProvider({ children }) {
  const [items, setItems] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)

  async function muat() {
    try {
      const res = await fetch(`${API}/item`)
      if (!res.ok) throw new Error(`Gagal memuat data (status ${res.status})`)
      setItems(await res.json())
    } catch (err) {
      setError(err.message)
    } finally {
      setLoading(false)
    }
  }

  useEffect(() => {
    muat()
  }, [])

  const tambah = async (item) => {
    const res = await fetch(`${API}/item`, {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify({ ...item, tahun: Number(item.tahun) }),
    })
    if (!res.ok) throw new Error(`Gagal menambah (status ${res.status})`)
    await muat()
  }

  const hapus = async (id) => {
    const res = await fetch(`${API}/item/${id}`, { method: 'DELETE' })
    if (!res.ok) throw new Error(`Gagal menghapus (status ${res.status})`)
    await muat()
  }

  return (
    <KoleksiContext.Provider value={{ items, loading, error, tambah, hapus }}>
      {children}
    </KoleksiContext.Provider>
  )
}
