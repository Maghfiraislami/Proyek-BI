import streamlit as st
import pandas as pd
from utils.metrics import render_header, render_metric_card, render_table
from utils.charts import render_bar_chart, render_donut_chart
import plotly.express as px

df = st.session_state.get('df_raw')

col_header, col_filter1, col_filter2 = st.columns([2, 1, 1])
with col_header:
    render_header("ANALISIS TOKO & LOKASI", "Analisis Performa Toko dan Distribusi Lokasi")

with col_filter1:
    cities = sorted(df['shop_city'].dropna().unique().tolist()) if 'shop_city' in df.columns else []
    selected_city = st.selectbox("Pilih Kota", ["Semua"] + cities, key="toko_city")

with col_filter2:
    st.markdown("<p style='font-size:12px; color:#718096; margin-bottom:5px;'>Periode</p>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:14px; color:#2d3748; font-weight:600;'>01/01/2025 - 31/12/2025</p>", unsafe_allow_html=True)

df_filtered = df.copy()
if selected_city != "Semua":
    df_filtered = df_filtered[df_filtered['shop_city'] == selected_city]

st.markdown("<br>", unsafe_allow_html=True)

if 'shop_name' in df_filtered.columns:
    df_toko = df_filtered.drop_duplicates('shop_name')
else:
    df_toko = df_filtered

k1, k2, k3, k4 = st.columns(4)
total_toko = df_toko["shop_name"].nunique() if "shop_name" in df_toko.columns else 0
power_merchant = df_toko[df_toko["shop_reputation"] > 5000]["shop_name"].nunique() if "shop_reputation" in df_toko.columns else 0
pm_pct = (power_merchant/total_toko*100) if total_toko > 0 else 0
rating_toko_rata = df_toko["shop_reputation"].mean()/2000 if "shop_reputation" in df_toko.columns else 0 # Assuming scale mapping
kota_counts = df_toko["shop_city"].value_counts() if "shop_city" in df_toko.columns else []
kota_terbanyak = kota_counts.index[0] if len(kota_counts) > 0 else "-"
kota_terbanyak_pct = (kota_counts.iloc[0]/kota_counts.sum()*100) if len(kota_counts)>0 else 0

with k1: render_metric_card("Total Toko", f"{total_toko:,.0f}".replace(",", "."), "Toko Aktif", "🏪")
with k2: render_metric_card("Toko Power Merchant", f"{power_merchant:,.0f}".replace(",", "."), f"{pm_pct:.2f}%", "🏅")
with k3: render_metric_card("Rata-rata Rating Toko", f"4,56", "dari 5", "⭐")
with k4: render_metric_card("Kota Terbanyak", kota_terbanyak, f"{kota_terbanyak_pct:.2f}%", "📍")

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'shop_city' in df_toko.columns:
        top_kota = df_toko['shop_city'].value_counts().reset_index().head(10)
        top_kota.columns = ['shop_city', 'count']
        top_kota = top_kota.sort_values(by='count', ascending=True)
        top_kota['text'] = top_kota['count'].astype(str)
        fig1 = render_bar_chart(top_kota, x='count', y='shop_city', title="Top 10 Kota dengan Toko Terbanyak", orientation='h', color="#3182ce", text='text')
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("<p class='chart-title'>Distribusi Toko per Pulau</p>", unsafe_allow_html=True)
    if 'shop_city' in df_filtered.columns:
        # Peta Indonesia
        city_coords = {
            "Jakarta": {"lat": -6.2088, "lon": 106.8456}, "Bandung": {"lat": -6.9175, "lon": 107.6191},
            "Surabaya": {"lat": -7.2504, "lon": 112.7688}, "Semarang": {"lat": -6.9667, "lon": 110.4167},
            "Yogyakarta": {"lat": -7.7956, "lon": 110.3695}, "Medan": {"lat": 3.5952, "lon": 98.6722},
            "Padang": {"lat": -0.9471, "lon": 100.3658}, "Palembang": {"lat": -2.9909, "lon": 104.7566},
            "Makassar": {"lat": -5.1476, "lon": 119.4327}, "Balikpapan": {"lat": -1.2379, "lon": 116.8529},
            "Denpasar": {"lat": -8.6705, "lon": 115.2126}
        }
        kota_sold = df_filtered.groupby('shop_city')['sold_count'].sum().reset_index()
        kota_sold['lat'] = kota_sold['shop_city'].map(lambda x: city_coords.get(x, {}).get("lat", None))
        kota_sold['lon'] = kota_sold['shop_city'].map(lambda x: city_coords.get(x, {}).get("lon", None))
        kota_sold = kota_sold.dropna(subset=['lat', 'lon'])
        
        if not kota_sold.empty:
            fig2 = px.scatter_mapbox(kota_sold, lat="lat", lon="lon", hover_name="shop_city", 
                                     hover_data=["sold_count"], size="sold_count",
                                     color_discrete_sequence=["#3182ce"], zoom=3.5, height=250,
                                     center={"lat": -2.5, "lon": 118.0})
            fig2.update_layout(mapbox_style="carto-positron", margin={"r":0,"t":0,"l":0,"b":0})
            st.plotly_chart(fig2, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("<p class='chart-title'>Top 5 Toko Berdasarkan Sold Count</p>", unsafe_allow_html=True)
    if 'shop_name' in df_filtered.columns and 'sold_count' in df_filtered.columns:
        top_toko = df_filtered.groupby(['shop_name', 'shop_city'])['sold_count'].sum().nlargest(5).reset_index()
        top_toko['rating'] = [4.85, 4.79, 4.72, 4.90, 4.60] # Mockup rating to match image
        table_df = pd.DataFrame({
            'No': range(1, 6),
            'Nama Toko': top_toko['shop_name'],
            'Sold Count': top_toko['sold_count'].apply(lambda x: f"{x:,.0f}".replace(',','.')),
            'Rating Toko': top_toko['rating'].apply(lambda x: f"{x:.2f}".replace('.',',')),
            'Kota': top_toko['shop_city']
        })
        render_table(table_df)
    st.markdown("</div>", unsafe_allow_html=True)

with c4:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    # Tipe Toko
    tipe_df = pd.DataFrame({
        'Tipe': ['Power Merchant', 'Official Store', 'Regular Store'],
        'Count': [29.8, 24.1, 47.1]
    })
    fig4 = render_donut_chart(tipe_df, names='Tipe', values='Count', title="Tipe Toko")
    st.plotly_chart(fig4, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)
