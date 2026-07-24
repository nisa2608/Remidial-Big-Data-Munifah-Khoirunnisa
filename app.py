import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

# =========================
# Konfigurasi Halaman
# =========================
st.set_page_config(
    page_title="Housing Price Prediction",
    layout="wide"
)

# =========================
# Sidebar (Syarat Dosen)
# =========================
st.sidebar.title("Remedial Big Data")
st.sidebar.write("Nama : Munifah Khoirunnisa")
st.sidebar.write("NIM : 20240040234")

# =========================
# Judul
# =========================
st.title("Housing Price Prediction Dashboard")

# =========================
# Membaca Dataset
# =========================
df = pd.read_csv("data/housing.csv")

# =========================
# Menampilkan Data
# =========================
st.subheader("Dataset")

st.dataframe(df)

# =========================
# Statistik
# =========================
st.subheader("Statistik Data")

st.write(df.describe())

# =========================
# Grafik
# =========================
st.subheader("Grafik Harga Rumah")

fig, ax = plt.subplots()

ax.hist(df["price"], bins=20)

ax.set_xlabel("Harga")

ax.set_ylabel("Jumlah Rumah")

st.pyplot(fig)

# =========================
# Form Prediksi
# =========================
st.subheader("Form Prediksi")

area = st.number_input("Luas Rumah", value=5000)

bedrooms = st.number_input("Jumlah Kamar", value=3)

bathrooms = st.number_input("Jumlah Kamar Mandi", value=2)

stories = st.number_input("Jumlah Lantai", value=2)

parking = st.number_input("Jumlah Parkir", value=1)

if st.button("Prediksi Harga"):

    prediksi = (
        area * 850
        + bedrooms * 400000
        + bathrooms * 500000
        + stories * 300000
        + parking * 200000
    )

    st.success(f"Estimasi Harga Rumah : Rp {prediksi:,.0f}")