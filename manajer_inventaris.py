import datetime
import pandas as pd
from model import KomponenHardware
import database

class ManajerInventaris:
    _db_setup_done = False

    def __init__(self):
        if not ManajerInventaris._db_setup_done:
            if database.setup_database_initial():
                ManajerInventaris._db_setup_done = True

    def tambah_komponen(self, komponen: KomponenHardware) -> bool:
        if not isinstance(komponen, KomponenHardware) or komponen.jumlah <= 0:
            return False
        sql = "INSERT INTO inventaris (nama_komponen, jumlah, kategori, proyek, tanggal) VALUES (?, ?, ?, ?, ?)"
        params = (komponen.nama_komponen, komponen.jumlah, komponen.kategori, komponen.proyek, komponen.tanggal.strftime("%Y-%m-%d"))
        last_id = database.execute_query(sql, params)
        if last_id is not None:
            komponen.id = last_id
            return True
        return False

    def hapus_komponen(self, id_komponen: int) -> bool:
        sql = "DELETE FROM inventaris WHERE id = ?"
        result = database.execute_query(sql, (id_komponen,))
        return result is not None

    def get_dataframe_inventaris(self) -> pd.DataFrame:
        query = "SELECT id, tanggal, kategori, nama_komponen, jumlah, proyek FROM inventaris ORDER BY tanggal DESC, id DESC"
        df = database.get_dataframe(query)
        if not df.empty:
            df = df[['id', 'tanggal', 'kategori', 'nama_komponen', 'jumlah', 'proyek']]
        return df

    def get_stok_per_kategori(self) -> pd.DataFrame:
        query = "SELECT kategori AS Kategori, SUM(jumlah) AS Total FROM inventaris GROUP BY kategori ORDER BY Total DESC"
        return database.get_dataframe(query)