# 🎬 Movie Tracker

Aplikasi desktop untuk mencatat dan melacak koleksi film pribadi — film yang sudah ditonton maupun yang ingin ditonton.

---

## 👨‍💻 Identitas

| | |
|---|---|
| **Nama** | M Rendi Maulana |
| **NIM** | F1D02310081 |

---

## 📋 Deskripsi

**Movie Tracker** adalah aplikasi manajemen koleksi film berbasis desktop yang dibangun menggunakan Python dan PySide6. Pengguna dapat menambahkan, mengedit, menghapus, dan mencari data film, serta menandai status tonton secara langsung. Data disimpan secara permanen menggunakan SQLite sehingga tetap tersedia saat aplikasi dibuka kembali.

---

## ✨ Fitur Utama

- ➕ **Tambah film** melalui dialog form terpisah
- ✏️ **Edit film** dengan klik dua kali pada tabel
- 🗑️ **Hapus film** dengan konfirmasi dialog
- ✅ **Toggle status** — Sudah Ditonton / Belum Ditonton (satu klik)
- 🔍 **Pencarian real-time** berdasarkan judul, genre, atau sutradara
- 🎛️ **Filter** berdasarkan status tonton
- 📊 **Statistik** jumlah total, sudah ditonton, dan belum ditonton
- 💾 **Penyimpanan permanen** ke database SQLite (`movie.db`)

---

## 🗂️ Struktur Project

```
movie_tracker/
│── main.py              # Entry point aplikasi
│── style.qss            # Stylesheet global (tema Dark Cinema)
│── movie.db             # Database SQLite (dibuat otomatis)
│
├── database/
│   ├── __init__.py
│   └── db_manager.py    # Semua operasi SQL (CRUD)
│
├── logic/
│   ├── __init__.py
│   └── validator.py     # Validasi input (tanpa PySide6/SQLite)
│
└── ui/
    ├── __init__.py
    ├── main_window.py   # Jendela utama — tampilan tabel & toolbar
    └── film_dialog.py   # Dialog tambah / edit film
```

---

## 🚀 Cara Menjalankan

### Prasyarat

- Python 3.10 atau lebih baru
- PySide6

### Instalasi dependensi

```bash
pip install PySide6
```

### Menjalankan aplikasi

```bash
cd movie_tracker
python main.py
```

> `movie.db` akan dibuat otomatis pada folder yang sama saat pertama kali dijalankan.

---

## 🛠️ Teknologi yang Digunakan

| Teknologi | Kegunaan |
|-----------|----------|
| **Python 3.10+** | Bahasa pemrograman utama |
| **PySide6** | Framework GUI desktop (Qt for Python) |
| **SQLite3** | Database lokal penyimpanan film |
| **QSS (Qt Style Sheets)** | Styling antarmuka dari file eksternal |

---

## 🗄️ Skema Database

Tabel `film` pada `movie.db`:

| Kolom | Tipe | Keterangan |
|-------|------|------------|
| `id` | INTEGER | Primary key, auto increment |
| `judul` | TEXT | Judul film (wajib) |
| `genre` | TEXT | Genre film (wajib) |
| `tahun` | INTEGER | Tahun rilis (wajib) |
| `rating` | REAL | Rating 0.0–10.0 (wajib) |
| `status` | TEXT | `Sudah Ditonton` / `Belum Ditonton` |
| `sutradara` | TEXT | Nama sutradara (wajib) |
| `catatan` | TEXT | Catatan pribadi (opsional) |

---

## 🔗 Tautan

- 📺 **Demo YouTube:** `[https://youtu.be/HeRmqVquSPI]`
- 💻 **Repository GitHub:** `https://github.com/R2e1n0d5y/pv26-miniproject-management-movie-F1D02310081`

---

## 📄 Lisensi

Project ini dibuat untuk keperluan tugas akademik mata kuliah Pemrograman Visual.
