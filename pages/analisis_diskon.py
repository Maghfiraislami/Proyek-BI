import streamlit as st
import pandas as pd
from utils.metrics import render_header, render_metric_card, render_table
from utils.charts import render_bar_chart, render_scatter_chart, render_donut_chart
import plotly.express as px

df = st.session_state.get('df_raw')

col_header, col_filter1, col_filter2 = st.columns([2, 1, 1])
with col_header:
    render_header("ANALISIS DISKON", "Analisis Efektivitas Diskon")

with col_filter1:
    cats = sorted(df['category_name'].dropna().unique().tolist()) if 'category_name' in df.columns else []
    selected_cat = st.selectbox("Pilih Kategori", ["Semua"] + cats, key="disc_cat")

with col_filter2:
    st.markdown("<p style='font-size:12px; color:#718096; margin-bottom:5px;'>Periode</p>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:14px; color:#2d3748; font-weight:600;'>01/01/2025 - 31/12/2025</p>", unsafe_allow_html=True)

df_filtered = df.copy()
if selected_cat != "Semua":
    df_filtered = df_filtered[df_filtered['category_name'] == selected_cat]

if 'discount_num' in df_filtered.columns:
    if df_filtered['discount_num'].dtype == object:
        df_filtered['discount_num_clean'] = df_filtered['discount_num'].astype(str).str.replace('%', '', regex=False).astype(float)
    else:
        df_filtered['discount_num_clean'] = df_filtered['discount_num']
else:
    df_filtered['discount_num_clean'] = 0

st.markdown("<br>", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
df_diskon = df_filtered[df_filtered["discount_num_clean"] > 0]
jumlah_produk_diskon = df_diskon["product_key"].nunique() if "product_key" in df_filtered.columns else 0
diskon_rata = df_filtered["discount_num_clean"].mean()
diskon_maks = df_filtered["discount_num_clean"].max()
korelasi = df_filtered['discount_num_clean'].corr(df_filtered['sold_count']) if 'sold_count' in df_filtered.columns else 0
korelasi_label = "Korelasi Positif" if korelasi > 0 else ("Korelasi Negatif" if korelasi < 0 else "Tidak Ada Korelasi")

with k1: render_metric_card("Produk dengan Diskon", f"{jumlah_produk_diskon:,.0f}".replace(",", "."), "Total", "🏷️")
with k2: render_metric_card("Rata-rata Diskon", f"{diskon_rata:.2f}%".replace(".", ","), "Rata-rata", "📉")
with k3: render_metric_card("Diskon Tertinggi", f"{diskon_maks:.0f}%", "Diskon Maksimum", "🎁")
with k4: render_metric_card("Korelasi Diskon vs Sold", f"{korelasi:.2f}".replace(".", ","), korelasi_label, "📈")

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'sold_count' in df_filtered.columns:
        bins = [-1, 0, 10, 30, 50, 100]
        labels = ['0%', '1-10%', '11-30%', '31-50%', '>50%']
        df_filtered['discount_range'] = pd.cut(df_filtered['discount_num_clean'], bins=bins, labels=labels)
        
        df_group = df_filtered[df_filtered['discount_range'] != '0%'].groupby('discount_range', observed=True)['sold_count'].sum().reset_index()
        df_group['text'] = df_group['sold_count'].apply(lambda x: f"{x:,.0f}".replace(',', '.'))
        
        fig1 = render_bar_chart(df_group, x='discount_range', y='sold_count', title="Penjualan Berdasarkan Kelompok Diskon", color="#00AA5B", text='text')
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    # Histogram of discount ranges, purple bars
    bins = [-1, 0, 10, 30, 50, 100]
    labels = ['0%', '1-10%', '11-30%', '31-50%', '>50%']
    df_filtered['discount_range'] = pd.cut(df_filtered['discount_num_clean'], bins=bins, labels=labels)
    dist_disc = df_filtered['discount_range'].value_counts().reset_index()
    dist_disc.columns = ['discount_range', 'count']
    dist_disc = dist_disc[dist_disc['discount_range'] != '0%'] # exclude 0% for the chart
    fig2 = render_bar_chart(dist_disc, x='discount_range', y='count', title="Distribusi Diskon Produk", color="#9b59b6")
    st.plotly_chart(fig2, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    st.markdown("<p class='chart-title'>Top 5 Produk dengan Diskon Tertinggi</p>", unsafe_allow_html=True)
    if 'name' in df_filtered.columns:
        top_diskon = df_filtered.sort_values(by='discount_num_clean', ascending=False).drop_duplicates('name').head(5)
        table_df = pd.DataFrame({
            'No': range(1, 6),
            'Nama Produk': top_diskon['name'].apply(lambda x: str(x)[:30] + '...'),
            'Diskon (%)': top_diskon['discount_num_clean'].apply(lambda x: f"{x:.0f}%"),
            'Harga': top_diskon['price'].apply(lambda x: f"Rp {x:,.0f}".replace(',','.')),
            'Sold Count': top_diskon['sold_count'].apply(lambda x: f"{x:,.0f}".replace(',','.'))
        })
        render_table(table_df)
    st.markdown("</div>", unsafe_allow_html=True)

with c4:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'sold_count' in df_filtered.columns:
        # Efektivitas diskon - just a mockup pie chart showing "Meningkatkan Penjualan", "Normal", "Tidak Efektif"
        df_diskon['efektif'] = df_diskon['sold_count'] > df_filtered['sold_count'].mean()
        efektif_counts = df_diskon['efektif'].value_counts().reset_index()
        efektif_counts['efektif'] = efektif_counts['efektif'].map({True: 'Meningkatkan Penjualan', False: 'Tidak Efektif'})
        # Add normal
        efektif_counts.loc[len(efektif_counts)] = ['Normal', len(df_filtered) - len(df_diskon)]
        fig4 = render_donut_chart(efektif_counts, names='efektif', values='count', title="Efektivitas Diskon")
        st.plotly_chart(fig4, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)
