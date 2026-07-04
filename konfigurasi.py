import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
NAMA_DB = 'inventaris_iot.db'
DB_PATH = os.path.join(BASE_DIR, NAMA_DB)

KATEGORI_KOMPONEN = [
    "Mikrokontroler", 
    "Sensor", 
    "Aktuator/Motor", 
    "Kabel & Jaringan", 
    "Part PC/Motherboard", 
    "Lainnya"
]