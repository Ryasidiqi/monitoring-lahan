import streamlit as st
import pandas as pd

# Konfigurasi Tampilan
st.set_page_config(page_title="Info Lahan QR", layout="centered")

# Fungsi Membaca Data
@st.cache_data
def load_data():
    try:
        df = pd.read_excel("data_lahan.xlsx")
        # Membersihkan nama kolom dari spasi tambahan
        df.columns = df.columns.str.strip()
        return df
    except:
        return None

df = load_data()

# Mengambil parameter 'blok' dari URL
id_blok_scan = st.query_params.get("blok")

if id_blok_scan:
    if df is not None:
        # Mencari data berdasarkan ID_Blok
        data_blok = df[df["ID_Blok"].astype(str) == str(id_blok_scan)]

        if not data_blok.empty:
            row = data_blok.iloc[0]
            st.success(f"📍 Terdeteksi: Blok {id_blok_scan}")
            
            # Tampilkan Foto jika ada kolom Link_Foto
            if "Link_Foto" in df.columns and pd.notna(row["Link_Foto"]):
                st.image(row["Link_Foto"], caption=f"Foto Lokasi Blok {id_blok_scan}", use_container_width=True)
            
            # Detail Informasi
            st.subheader("Informasi Lahan")
            st.info(f"👤 **Pemilik:** {row['Pemilik']}")
            st.info(f"📏 **Luas:** {row['Luas (m2)']} m²")
            st.info(f"🚩 **Status:** {row['Status']}")
            st.info(f"📍 **Lokasi:** {row['Lokasi']}")
            
            if st.button("⬅️ Lihat Semua Daftar"):
                st.query_params.clear()
                st.rerun()
        else:
            st.error(f"Data Blok {id_blok_scan} tidak ditemukan.")
    else:
        st.error("File data_lahan.xlsx tidak ditemukan di server.")
else:
    st.title("🏗️ Sistem Informasi Lahan")
    st.write("Scan QR Code di patok lahan untuk melihat detail informasi.")
    if df is not None:
        st.dataframe(df, use_container_width=True)
    else:
        st.warning("Silakan upload file 'data_lahan.xlsx' terlebih dahulu.")