
class Karyawan:
    def __init__(self, nama, jabatan, gaji, id=None):
        self.id = id
        self.nama = nama
        self.jabatan = jabatan
        self.gaji = gaji

    def tampilkan_data(self):
        return {
            "id": self.id,
            "nama": self.nama,
            "jabatan": self.jabatan,
            "gaji": self.gaji
        }

    def __str__(self):
        return (
            f"ID: {self.id}, "
            f"Nama: {self.nama}, "
            f"Jabatan: {self.jabatan}, "
            f"Gaji: Rp{self.gaji:,.0f}"
        )
