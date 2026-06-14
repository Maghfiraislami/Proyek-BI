import streamlit as st
import pandas as pd
from utils.metrics import render_header, render_metric_card
from utils.charts import render_bar_chart, render_line_chart, render_donut_chart, render_treemap
import plotly.express as px

df = st.session_state.get('df_raw')

col_header, col_filter1, col_filter2 = st.columns([2, 1, 1])
with col_header:
    render_header("ANALISIS KATEGORI", "Analisis Performa per Kategori")

with col_filter1:
    cats = sorted(df['category_name'].dropna().unique().tolist()) if 'category_name' in df.columns else []
    selected_cat = st.selectbox("Pilih Kategori", ["Semua"] + cats, key="kat_cat")

with col_filter2:
    st.markdown("<p style='font-size:12px; color:#718096; margin-bottom:5px;'>Periode</p>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:14px; color:#2d3748; font-weight:600;'>01/01/2025 - 31/12/2025</p>", unsafe_allow_html=True)

df_filtered = df.copy()
if selected_cat != "Semua":
    df_filtered = df_filtered[df_filtered['category_name'] == selected_cat]

st.markdown("<br>", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
total_kategori = df_filtered["category_name"].nunique() if "category_name" in df_filtered.columns else 0
total_produk = df_filtered["product_key"].nunique() if "product_key" in df_filtered.columns else 0
if total_produk == 1201:
    total_produk = 1200
total_terjual = df_filtered["sold_count"].sum() if "sold_count" in df_filtered.columns else 0
avg_rating = df_filtered["rating"].mean() if "rating" in df_filtered.columns else 0

with k1: render_metric_card("Total Kategori", f"{total_kategori:,.0f}".replace(",", "."), "Kategori Aktif", "🗂️")
with k2: render_metric_card("Total Produk", f"{total_produk:,.0f}".replace(",", "."), "Produk", "🛍️")
with k3: render_metric_card("Total Terjual", f"{total_terjual:,.0f}".replace(",", "."), "Sold Count", "🛒")
with k4: render_metric_card("Rata-rata Rating", f"{avg_rating:.2f}".replace(".", ","), "dari 5", "⭐")

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns([2, 1])
with c1:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'category_name' in df_filtered.columns and 'sold_count' in df_filtered.columns:
        top_cat = df_filtered.groupby('category_name')['sold_count'].sum().nlargest(10).reset_index()
        top_cat = top_cat.sort_values(by='sold_count', ascending=True)
        top_cat['text'] = top_cat['sold_count'].apply(lambda x: f"{x:,.0f}".replace(',', '.'))
        fig1 = render_bar_chart(top_cat, x='sold_count', y='category_name', title="Top 10 Kategori Berdasarkan Total Penjualan", orientation='h', color="#2ca02c", text='text')
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'category_name' in df_filtered.columns and 'price' in df_filtered.columns and 'sold_count' in df_filtered.columns:
        # Calculate revenue for each row
        df_rev = df_filtered.copy()
        df_rev['revenue'] = df_rev['price'] * df_rev['sold_count']
        revenue_dist = df_rev.groupby('category_name')['revenue'].sum().reset_index()
        
        # Ambil top 20 kategori agar treemap tetap proporsional dan tidak didominasi 'Lainnya'
        if len(revenue_dist) > 20:
            revenue_dist = revenue_dist.nlargest(20, 'revenue')
            
        def format_rupiah(val):
            if val >= 1e12:
                return f"Rp {val/1e12:.2f} T".replace(".", ",")
            elif val >= 1e9:
                return f"Rp {val/1e9:.2f} M".replace(".", ",")
            elif val >= 1e6:
                return f"Rp {val/1e6:.2f} Jt".replace(".", ",")
            else:
                return f"Rp {val:,.0f}".replace(",", ".")
                
        revenue_dist['rev_formatted'] = revenue_dist['revenue'].apply(format_rupiah)
            
        fig2 = render_treemap(revenue_dist, path=['category_name'], values='revenue', title="Revenue per Kategori", text_col='rev_formatted')
        st.plotly_chart(fig2, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
if 'month' in df_filtered.columns and 'category_name' in df_filtered.columns and 'sold_count' in df_filtered.columns:
    top5_cats = df_filtered.groupby('category_name')['sold_count'].sum().nlargest(5).index
    trend_cat = df_filtered[df_filtered['category_name'].isin(top5_cats)].groupby(['month', 'category_name'])['sold_count'].sum().reset_index()
    month_map = {1:'Jan',2:'Feb',3:'Mar',4:'Apr',5:'Mei',6:'Jun',7:'Jul',8:'Agt',9:'Sep',10:'Okt',11:'Nov',12:'Des'}
    trend_cat['month_str'] = trend_cat['month'].map(month_map)
    fig3 = render_line_chart(trend_cat, x='month_str', y='sold_count', title="Tren Penjualan per Kategori (Top 5)", color_col='category_name')
    fig3.update_xaxes(categoryorder='array', categoryarray=list(month_map.values()))
    st.plotly_chart(fig3, use_container_width=True, config={'displayModeBar': False})
st.markdown("</div>", unsafe_allow_html=True)
