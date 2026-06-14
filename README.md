# 📚 REST API Buku — Django (UAS Kualitas Perangkat Lunak)

## ⚙️ Cara Menjalankan

```bash
# 1. Install dependensi
pip install -r requirements.txt

# 2. Buat database & tabel
python manage.py makemigrations books
python manage.py migrate

# 3. Jalankan server
python manage.py runserver
```

Server berjalan di: `http://127.0.0.1:8000`

---

## 🔗 Daftar Endpoint

| Method | Endpoint                  | Keterangan              |
|--------|---------------------------|-------------------------|
| GET    | /api/books/               | Ambil semua buku        |
| POST   | /api/books/               | Tambah buku baru        |
| GET    | /api/books/<id>/          | Detail satu buku        |
| PUT    | /api/books/<id>/          | Update buku             |
| DELETE | /api/books/<id>/          | Hapus buku              |

---

## 🧪 Panduan Pengujian Postman

### 1. POST — Tambah Buku Baru
- **Method:** `POST`
- **URL:** `http://127.0.0.1:8000/api/books/`
- **Headers:** `Content-Type: application/json`
- **Body (raw JSON):**
```json
{
  "judul": "Clean Code",
  "pengarang": "Robert C. Martin",
  "tahun": 2008,
  "stok": 5
}
```
- **Response yang diharapkan — 201 Created:**
```json
{
  "status": "success",
  "message": "Buku berhasil ditambahkan",
  "data": {
    "id": 1,
    "judul": "Clean Code",
    "pengarang": "Robert C. Martin",
    "tahun": 2008,
    "stok": 5,
    "created_at": "2024-01-01 10:00:00",
    "updated_at": "2024-01-01 10:00:00"
  }
}
```
> **Keterangan laporan:** Menambahkan data buku baru ke database menggunakan endpoint `POST /api/books/`. Pengujian berhasil dengan status code **201 Created** dan data berhasil disimpan ke database.

---

### 2. GET — Ambil Semua Buku
- **Method:** `GET`
- **URL:** `http://127.0.0.1:8000/api/books/`
- **Response yang diharapkan — 200 OK:**
```json
{
  "status": "success",
  "message": "Data buku berhasil diambil",
  "total": 1,
  "data": [
    {
      "id": 1,
      "judul": "Clean Code",
      "pengarang": "Robert C. Martin",
      "tahun": 2008,
      "stok": 5,
      "created_at": "2024-01-01 10:00:00",
      "updated_at": "2024-01-01 10:00:00"
    }
  ]
}
```
> **Keterangan laporan:** Mengambil seluruh data buku yang tersedia pada sistem menggunakan endpoint `GET /api/books/`. Pengujian berhasil dengan status code **200 OK** dan seluruh data buku berhasil ditampilkan.

---

### 3. GET — Detail Satu Buku (bonus)
- **Method:** `GET`
- **URL:** `http://127.0.0.1:8000/api/books/1/`
- **Response yang diharapkan — 200 OK:**
```json
{
  "status": "success",
  "message": "Data buku ID 1 berhasil diambil",
  "data": { ... }
}
```
> **Keterangan laporan:** Mengambil detail data buku berdasarkan ID menggunakan endpoint `GET /api/books/1/`. Pengujian berhasil dengan status code **200 OK**.

---

### 4. PUT — Update Buku
- **Method:** `PUT`
- **URL:** `http://127.0.0.1:8000/api/books/1/`
- **Headers:** `Content-Type: application/json`
- **Body (raw JSON):**
```json
{
  "judul": "Clean Code (Edisi Revisi)",
  "pengarang": "Robert C. Martin",
  "tahun": 2009,
  "stok": 10
}
```
- **Response yang diharapkan — 200 OK:**
```json
{
  "status": "success",
  "message": "Buku ID 1 berhasil diperbarui",
  "data": {
    "id": 1,
    "judul": "Clean Code (Edisi Revisi)",
    "pengarang": "Robert C. Martin",
    "tahun": 2009,
    "stok": 10,
    "created_at": "2024-01-01 10:00:00",
    "updated_at": "2024-01-01 10:05:00"
  }
}
```
> **Keterangan laporan:** Memperbarui data buku berdasarkan ID menggunakan endpoint `PUT /api/books/1/`. Pengujian berhasil dengan status code **200 OK** dan data berhasil diperbarui di database.

---

### 5. DELETE — Hapus Buku
- **Method:** `DELETE`
- **URL:** `http://127.0.0.1:8000/api/books/1/`
- **Response yang diharapkan — 200 OK:**
```json
{
  "status": "success",
  "message": "Buku ID 1 berhasil dihapus",
  "data": null
}
```
> **Keterangan laporan:** Menghapus data buku berdasarkan ID menggunakan endpoint `DELETE /api/books/1/`. Pengujian berhasil dengan status code **200 OK** dan data berhasil dihapus dari database.

---

### ❌ Contoh Response Error (400 / 404)
**POST tanpa field wajib → 400 Bad Request:**
```json
{
  "status": "error",
  "message": "Field 'judul', 'pengarang', dan 'tahun' wajib diisi"
}
```
**GET/PUT/DELETE ID tidak ada → 404 Not Found:**
```json
{
  "status": "error",
  "message": "Buku dengan ID 99 tidak ditemukan"
}
```

---

## 📁 Struktur Project

```
django_api/
├── manage.py
├── requirements.txt
├── db.sqlite3          ← dibuat otomatis setelah migrate
├── core/
│   ├── __init__.py
│   ├── settings.py
│   └── urls.py
└── books/
    ├── __init__.py
    ├── apps.py
    ├── models.py
    └── views.py
```
