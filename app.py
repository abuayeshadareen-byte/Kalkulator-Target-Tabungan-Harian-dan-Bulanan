import streamlit as st
import math

st.set_page_config(
    page_title="Kalkulator Tabungan",
    page_icon="💰"
)

st.title("💰 Kalkulator Target Tabungan")
st.write("Hitung target tabungan harian dan bulananmu!")

st.subheader("Masukkan Data Tabungan")

target = st.number_input(
    "Target Tabungan (Rp)",
    min_value=0,
    value=5000000
)

waktu = st.number_input(
    "Lama Menabung (Bulan)",
    min_value=1,
    value=10
)

tabungan_awal = st.number_input(
    "Tabungan Saat Ini (Rp)",
    min_value=0,
    value=500000
)

if st.button("Hitung Tabungan"):

    if target <= 0:
        st.error("Target tabungan harus lebih dari 0!")

    elif tabungan_awal >= target:
        st.success("Selamat! Target tabungan sudah tercapai!")

    else:
        sisa = target - tabungan_awal

        bulanan = math.ceil(sisa / waktu)
        harian = math.ceil(sisa / (waktu * 30))

        persen = (tabungan_awal / target) * 100

        st.subheader("📊 Hasil Perhitungan")

        st.metric("Target Tabungan", f"Rp{target:,.0f}")
        st.metric("Sisa Target", f"Rp{sisa:,.0f}")

        st.success(
            f"Tabungan per hari: Rp{harian:,.0f}"
        )

        st.info(
            f"Tabungan per bulan: Rp{bulanan:,.0f}"
        )

        st.progress(min(persen / 100, 1.0))

        st.write(
            f"Progres tabungan: {persen:.1f}%"
        )



