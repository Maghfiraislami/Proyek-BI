import streamlit as st
import datetime
from database.queries import load_data

st.set_page_config(
    page_title="Dashboard Tokopedia",
    layout="wide"
)

# Load CSS
def load_custom_css():
    try:
        with open("assets/style.css", encoding="utf-8") as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass

load_custom_css()



# Load raw data into session state
df = load_data()
if df is not None:
    st.session_state['df_raw'] = df
else:
    st.error("Data gagal dimuat. Periksa koneksi database Anda.")

# Define pages using st.navigation
pages = [
    st.Page("pages/overview.py", title="Overview"),
    st.Page("pages/analisis_produk.py", title="Analisis Produk"),
    st.Page("pages/analisis_kategori.py", title="Analisis Kategori"),
    st.Page("pages/analisis_diskon.py", title="Analisis Diskon"),
    st.Page("pages/analisis_toko.py", title="Analisis Toko & Lokasi"),
    st.Page("pages/analisis_engagement.py", title="Analisis Engagement"),
    st.Page("pages/insight_rekomendasi.py", title="Insight & Rekomendasi"),
    st.Page("pages/tentang_dashboard.py", title="Tentang Dashboard")
]

pg = st.navigation(pages)
pg.run()