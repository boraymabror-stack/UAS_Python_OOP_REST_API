
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from database import get_connection, create_table
from models import Karyawan

app = FastAPI(
    title="API Manajemen Data Karyawan",
    description="REST API CRUD menggunakan Python OOP dan SQLite",
    version="1.0.0"
)

create_table()


class KaryawanInput(BaseModel):
    nama: str
    jabatan: str
    gaji: float


@app.get("/")
def home():
    return {
        "pesan": "Selamat datang di API Manajemen Data Karyawan"
    }


# CREATE
@app.post("/karyawan")
def tambah_karyawan(data: KaryawanInput):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO karyawan (nama, jabatan, gaji) VALUES (?, ?, ?)",
        (data.nama, data.jabatan, data.gaji)
    )

    conn.commit()
    karyawan_id = cursor.lastrowid
    conn.close()

    karyawan = Karyawan(
        data.nama, data.jabatan, data.gaji, karyawan_id
    )

    return karyawan.tampilkan_data()


# READ
@app.get("/karyawan")
def lihat_karyawan():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM karyawan")
    rows = cursor.fetchall()
    conn.close()

    return [dict(row) for row in rows]


# READ BY ID
@app.get("/karyawan/{karyawan_id}")
def detail_karyawan(karyawan_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "SELECT * FROM karyawan WHERE id = ?",
        (karyawan_id,)
    )
    row = cursor.fetchone()
    conn.close()

    if row is None:
        raise HTTPException(
            status_code=404,
            detail="Karyawan tidak ditemukan"
        )

    return dict(row)


# UPDATE
@app.put("/karyawan/{karyawan_id}")
def ubah_karyawan(karyawan_id: int, data: KaryawanInput):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        """UPDATE karyawan
        SET nama = ?, jabatan = ?, gaji = ?
        WHERE id = ?""",
        (data.nama, data.jabatan, data.gaji, karyawan_id)
    )

    conn.commit()
    berhasil = cursor.rowcount
    conn.close()

    if berhasil == 0:
        raise HTTPException(
            status_code=404,
            detail="Karyawan tidak ditemukan"
        )

    return {"pesan": "Data karyawan berhasil diperbarui"}


# DELETE
@app.delete("/karyawan/{karyawan_id}")
def hapus_karyawan(karyawan_id: int):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM karyawan WHERE id = ?",
        (karyawan_id,)
    )

    conn.commit()
    berhasil = cursor.rowcount
    conn.close()

    if berhasil == 0:
        raise HTTPException(
            status_code=404,
            detail="Karyawan tidak ditemukan"
        )

    return {"pesan": "Data karyawan berhasil dihapus"}
