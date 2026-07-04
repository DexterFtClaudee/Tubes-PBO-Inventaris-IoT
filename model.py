import datetime

class KomponenHardware:
    def __init__(self, nama_komponen: str, jumlah: int, kategori: str, proyek: str, tanggal: datetime.date, id_komponen: int | None = None):
        self.id = id_komponen
        self.nama_komponen = str(nama_komponen) if nama_komponen else "Tanpa Nama"
        self.jumlah = int(jumlah) if int(jumlah) > 0 else 0
        self.kategori = str(kategori) if kategori else "Lainnya"
        self.proyek = str(proyek) if proyek else "-"
        
        if isinstance(tanggal, datetime.date):
            self.tanggal = tanggal
        else:
            self.tanggal = datetime.date.today()