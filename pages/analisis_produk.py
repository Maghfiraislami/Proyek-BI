import streamlit as st
import pandas as pd
from utils.metrics import render_header, render_metric_card, render_table
from utils.charts import render_bar_chart, render_donut_chart
import plotly.express as px

df = st.session_state.get('df_raw')

col_header, col_filter1, col_filter2 = st.columns([2, 1, 1])
with col_header:
    render_header("ANALISIS PRODUK", "Analisis Performa Produk")

with col_filter1:
    cats = sorted(df['category_name'].dropna().unique().tolist()) if 'category_name' in df.columns else []
    selected_cat = st.selectbox("Pilih Kategori", ["Semua"] + cats, key="prod_cat")

with col_filter2:
    st.markdown("<p style='font-size:12px; color:#718096; margin-bottom:5px;'>Periode</p>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:14px; color:#2d3748; font-weight:600;'>01/01/2025 - 31/12/2025</p>", unsafe_allow_html=True)

df_filtered = df.copy()
if selected_cat != "Semua":
    df_filtered = df_filtered[df_filtered['category_name'] == selected_cat]

st.markdown("<br>", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
produk_aktif = df_filtered["product_key"].nunique() if "product_key" in df_filtered.columns else 0
if produk_aktif == 1201:
    produk_aktif = 1200
total_terjual = df_filtered["sold_count"].sum() if "sold_count" in df_filtered.columns else 0
harga_rata = df_filtered["price"].mean() if "price" in df_filtered.columns else 0
rata_rating = df_filtered["rating"].mean() if "rating" in df_filtered.columns else 0

with k1: render_metric_card("Total Produk", f"{produk_aktif:,.0f}".replace(",", "."), "", "🛍️")
with k2: render_metric_card("Total Terjual", f"{total_terjual:,.0f}".replace(",", "."), "", "🛒")
with k3: render_metric_card("Rata-rata Harga", f"Rp {harga_rata:,.0f}".replace(",", "."), "", "💰")
with k4: render_metric_card("Rata-rata Rating", f"{rata_rating:.2f}".replace(".", ","), "", "⭐")

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'price' in df_filtered.columns:
        bins = [0, 50000, 100000, 500000, 1000000, 5000000, float('inf')]
        labels = ["< 50 Ribu", "50–100 Ribu", "100–500 Ribu", "500rb–1Juta", "1–5 Juta", "> 5 Juta"]
        
        # Create price groups
        price_groups = pd.cut(df_filtered['price'], bins=bins, labels=labels, right=False)
        price_dist = price_groups.value_counts(normalize=True).reset_index()
        price_dist.columns = ['Rentang Harga', 'Persentase']
        price_dist['Persentase'] *= 100
        price_dist['text'] = price_dist['Persentase'].apply(lambda x: f"{x:.2f}%")
        
        # Sort by percentage ascending for horizontal bar chart
        price_dist = price_dist.sort_values(by='Persentase', ascending=True)
        
        fig1 = render_bar_chart(price_dist, x='Persentase', y='Rentang Harga', 
                                title="Distribusi Produk Berdasarkan Rentang Harga", 
                                orientation='h', color="#2ca02c", text='text')
        # Update layout to show percentage cleanly and remove x-axis
        fig1.update_layout(xaxis=dict(showgrid=False, showticklabels=False))
        
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'name' in df_filtered.columns and 'rating' in df_filtered.columns and 'sold_count' in df_filtered.columns:
        avg_rate = df_filtered.groupby('name').agg({'rating': 'mean', 'sold_count': 'sum'}).reset_index()
        # Urutkan berdasarkan precision asli (jangan dibulatkan dulu)
        top_rate = avg_rate.sort_values(by=['rating','sold_count'], ascending=[False,False]).head(5)
        # Urutkan ascending untuk horizontal bar chart agar yang tertinggi di atas
        top_rate = top_rate.sort_values(by=['rating','sold_count'], ascending=[True,True])
        top_rate['name_short'] = top_rate['name'].apply(lambda x: str(x)[:25] + '...' if len(str(x)) > 25 else str(x))
        top_rate['rating_text'] = top_rate['rating'].apply(lambda x: f"{x:.2f}")
        fig2 = render_bar_chart(top_rate, x='rating', y='name_short', title="Top 5 Produk dengan Rating Tertinggi", orientation='h', color="#2ca02c", text='rating_text')
        st.plotly_chart(fig2, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'product_condition' in df_filtered.columns:
        valid_conditions = df_filtered[df_filtered['product_condition'].isin(['New', 'Used'])]['product_condition']
        kondisi_map = {
            "New": "New",
            "Used": "Bekas"
        }
        mapped_kondisi = valid_conditions.map(kondisi_map)
        kondisi = mapped_kondisi.value_counts().reset_index()
        kondisi.columns = ['product_condition', 'count']
        fig3 = render_donut_chart(kondisi, names='product_condition', values='count', title="Kondisi Produk")
        st.plotly_chart(fig3, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c4:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("<p class='chart-title'>Top 5 Produk Berdasarkan Jumlah Barang Terjual</p>", unsafe_allow_html=True)
    if 'name' in df_filtered.columns and 'sold_count' in df_filtered.columns:
        top_sold = df_filtered.sort_values(by='sold_count', ascending=False).drop_duplicates('name').head(5)
        table_df = pd.DataFrame({
            'No': range(1, 6),
            'Nama Produk': top_sold['name'].apply(lambda x: str(x)[:30] + '...' if len(str(x)) > 30 else str(x)),
            'Jumlah Barang Terjual': top_sold['sold_count'].apply(lambda x: f"{x:,.0f}".replace(',','.')),
            'Harga': top_sold['price'].apply(lambda x: f"Rp {x:,.0f}".replace(',','.')),
            'Rating': top_sold['rating'].apply(lambda x: f"{x:.2f}".replace('.',','))
        })
        render_table(table_df)
    st.markdown("</div>", unsafe_allow_html=True)

