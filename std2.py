import streamlit as st
import pandas as pd
from datetime import datetime

st.set_page_config(page_title="Aplikasi Pemesanan", page_icon="🍽", layout="wide")

st.markdown("""
<style>

.stApp{
    background: linear-gradient(to right,#E3F2FD,#FFFFFF);
}

/* Sidebar */
[data-testid="stSidebar"]{
    background:#1565C0;
}

[data-testid="stSidebar"] *{
    color:white;
}

/* Card Metric */
div[data-testid="metric-container"]{
    background:white;
    border-radius:15px;
    padding:15px;
    box-shadow:0px 5px 12px rgba(0,0,0,0.2);
}

/* Tombol */
.stButton>button{
    background:#1565C0;
    color:white;
    border-radius:10px;
    height:45px;
    width:100%;
    font-size:17px;
}

.stButton>button:hover{
    background:#0D47A1;
}

</style>
""", unsafe_allow_html=True)

st.title("🍽 Aplikasi Pemesanan Makanan & Minuman")

# ===========================
# DAFTAR MENU
# ===========================

menu = {
    "Makanan Berat": {
        "Nasi Goreng": 10000,
        "Mie Ayam": 12000,
        "Ayam Geprek": 13000,
        "Sate Ayam": 15000
    },

    "Makanan Ringan": {
        "Kentang Goreng": 15000,
        "Roti Bakar": 17000,
        "Pisang Goreng": 12000
    },

    "Snack": {
        "Keripik": 1000,
        "Biskuit": 2000,
        "Coklat": 3000
    },

    "Minuman": {
        "Es Teh": 6000,
        "Jus Jeruk": 7000,
        "Kopi": 5000,
        "Air Mineral": 4000
    }
}

pesanan = []

st.header("Input Pesanan")

nama = st.text_input("Nama Pemesan", "Anton")

kategori = st.selectbox(
    "Kategori",
    list(menu.keys())
)

makanan = st.selectbox(
    "Pilih Menu",
    list(menu[kategori].keys())
)

harga = menu[kategori][makanan]

st.write("Harga : Rp {:,}".format(harga).replace(",", "."))

jumlah = st.number_input(
    "Jumlah",
    min_value=1,
    value=1
)

if st.button("Tambah Pesanan"):

    total = harga * jumlah

    pesanan.append({
        "Kategori": kategori,
        "Menu": makanan,
        "Harga": harga,
        "Jumlah": jumlah,
        "Total": total
    })

    st.success("Pesanan berhasil ditambahkan.")

if len(pesanan) > 0:

    df = pd.DataFrame(pesanan)

    st.subheader("Daftar Pesanan")

    st.dataframe(df, use_container_width=True)

    grand_total = df["Total"].sum()

    st.success(
        "Grand Total : Rp {:,}".format(grand_total).replace(",", ".")
    )
    # =====================================================
# SESSION STATE
# =====================================================

if "pesanan" not in st.session_state:
    st.session_state.pesanan = []

# =====================================================
# TOMBOL TAMBAH PESANAN
# =====================================================

if st.button("🛒 Tambah Pesanan"):

    total = harga * jumlah

    st.session_state.pesanan.append({
        "Kategori": kategori,
        "Menu": makanan,
        "Harga": harga,
        "Jumlah": jumlah,
        "Total": total
    })

    st.success("Pesanan berhasil ditambahkan.")

# =====================================================
# TAMPILKAN PESANAN
# =====================================================

if len(st.session_state.pesanan) > 0:

    df = pd.DataFrame(st.session_state.pesanan)

    st.markdown("---")
    st.subheader("🧾 Daftar Pesanan")

    st.dataframe(df, use_container_width=True)

    grand_total = df["Total"].sum()

    st.markdown("## 💰 Ringkasan Pembayaran")

    col1, col2 = st.columns(2)

    col1.metric(
        "Jumlah Item",
        len(df)
    )

    col2.metric(
        "Grand Total",
        "Rp {:,}".format(grand_total).replace(",", ".")
    )

    st.markdown("---")

    if st.button("🗑 Hapus Semua Pesanan"):

        st.session_state.pesanan.clear()

        st.success("Semua pesanan berhasil dihapus.")

        st.rerun()

# =====================================================
# CETAK STRUK
# =====================================================

    st.subheader("🧾 Struk Pembayaran")

    st.write("Tanggal :", datetime.now().strftime("%d-%m-%Y %H:%M"))
    st.write("Nama Pemesan :", nama)

    st.table(df)

    st.markdown(
        f"## Total Bayar : Rp {'{:,.0f}'.format(grand_total).replace(',', '.')}"
    )

# =====================================================
# SIMPAN CSV
# =====================================================

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇ Download Struk (CSV)",
        data=csv,
        file_name="struk_pesanan.csv",
        mime="text/csv"
    )
    from fpdf import FPDF
import os

if len(st.session_state.pesanan) > 0:

    if st.button("📄 Buat Struk PDF"):

        pdf = FPDF()
        pdf.add_page()

        pdf.set_font("Arial", "B", 16)
        pdf.cell(0, 10, "STRUK PEMBAYARAN", ln=True, align="C")

        pdf.set_font("Arial", "", 12)
        pdf.cell(0, 10, f"Nama : {nama}", ln=True)
        pdf.cell(0, 10, f"Tanggal : {datetime.now().strftime('%d-%m-%Y %H:%M')}", ln=True)

        pdf.ln(5)

        for item in st.session_state.pesanan:
            pdf.cell(
                0,
                10,
                f"{item['Menu']} x{item['Jumlah']} = Rp {item['Total']:,}".replace(",", "."),
                ln=True
            )

        pdf.ln(5)

        pdf.set_font("Arial", "B", 12)
        pdf.cell(
            0,
            10,
            f"TOTAL : Rp {grand_total:,}".replace(",", "."),
            ln=True
        )

        nama_file = "struk_pesanan.pdf"
        pdf.output(nama_file)

        with open(nama_file, "rb") as file:
            st.download_button(
                "⬇ Download Struk PDF",
                data=file,
                file_name=nama_file,
                mime="application/pdf"
            )