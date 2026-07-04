import streamlit as st
import datetime
from model import KomponenHardware
from manajer_inventaris import ManajerInventaris
from konfigurasi import KATEGORI_KOMPONEN

st.set_page_config(page_title="Inventaris Hardware & IoT", layout="wide")

@st.cache_resource
def get_manager():
    return ManajerInventaris()

inventaris = get_manager()

def halaman_input():
    st.header("Tambah Komponen Baru")
    with st.form("form_tambah_komponen", clear_on_submit=True):
        col1, col2 = st.columns(2)
        with col1:
            nama = st.text_input("Nama Komponen*", placeholder="Contoh: ESP32-CAM / Arduino Uno")
            kategori = st.selectbox("Kategori*", KATEGORI_KOMPONEN)
        with col2:
            proyek = st.text_input("Untuk Proyek Apa?", placeholder="Contoh: Tesla Vision / Antena")
            jumlah = st.number_input("Jumlah Stok*", min_value=1, step=1)
            
        tanggal = st.date_input("Tanggal Masuk*", value=datetime.date.today())
        
        if st.form_submit_button("Simpan ke Inventaris"):
            if not nama:
                st.warning("Nama komponen wajib diisi!")
            else:
                komp = KomponenHardware(nama, int(jumlah), kategori, proyek, tanggal)
                if inventaris.tambah_komponen(komp):
                    st.success("Komponen berhasil disimpan!")
                    st.cache_data.clear()
                    st.rerun()
                else:
                    st.error("Gagal menyimpan data.")

def halaman_riwayat():
    st.header("Data Inventaris Keseluruhan")
    df = inventaris.get_dataframe_inventaris()
    
    if df.empty:
        st.info("Belum ada komponen yang dicatat.")
    else:
        for index, row in df.iterrows():
            col1, col2 = st.columns([5, 1])
            with col1:
                st.write(f"**{row['nama_komponen']}** ({row['jumlah']} pcs) - *{row['kategori']}* | Proyek: {row['proyek']}")
            with col2:
                if st.button("Hapus", key=f"del_{row['id']}"):
                    if inventaris.hapus_komponen(row['id']):
                        st.success("Dihapus!")
                        st.cache_data.clear()
                        st.rerun()

def halaman_ringkasan():
    st.header("Ringkasan Stok Komponen")
    df_stok = inventaris.get_stok_per_kategori()
    
    if df_stok.empty:
        st.info("Data stok masih kosong.")
    else:
        col1, col2 = st.columns(2)
        with col1:
            st.dataframe(df_stok, use_container_width=True, hide_index=True)
        with col2:
            st.bar_chart(df_stok.set_index("Kategori")["Total"])

# Sidebar Menu
st.sidebar.title("📦 Tracker Hardware IoT")
menu = st.sidebar.radio("Pilih Menu:", ["Tambah Komponen", "Riwayat Inventaris", "Ringkasan Stok"])

if menu == "Tambah Komponen":
    halaman_input()
elif menu == "Riwayat Inventaris":
    halaman_riwayat()
elif menu == "Ringkasan Stok":
    halaman_ringkasan()