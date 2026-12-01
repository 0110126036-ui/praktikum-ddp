from pathlib import Path
import pandas as pd
import streamlit as st

st.title("Penjualan Kantin")
st.caption("Aplikasi Untuk Memantau Penjualan")

# Membaca dataset dan hitung emzet penjualan
data = pd.read_csv(
    Path(__file__).with_name ("Penjualan_kantin.csv"),
    parse_dates=["tanggal"]
)
data["omzet"] = data["harga_satuan"] * data["jumlah"]

# filter di sidebar 
periode = st.sidebar.date_input(
    "Pilih Periode Tanggal",
    value=(data["tanggal"].min(), data["tanggal"].max())
)

if len(periode) != 2:
    st.info("Silahkan Pilih Periode Tanggal yang valid.")
    st.stop()

data = data[data.tanggal.dt.date.between(periode[0], periode[1])]

if data.empty:
    st.warning("tidak ada penjualan pada periode ini")
    st.stop()

# Dua Metrik utama: omzet dan jumlah penjualan
kolom1, kolom2 = st.columns(2)
omzet = f"Rp{data['omzet'].sum():,.0f}".replace(",",".")

kolom1.metric("omzet Penjualan", omzet)
kolom2.metric("Jumlah penjualan", f"{data['jumlah'].sum()} unit")

# Grafik dan tabel penjualan
st.subheader("Omzet per Hari")
st.line_chart(data.groupby("tanggal")["omzet"].sum())

st.subheader("Rincian Penjualan")
st.dataframe(data, hide_index=True)

