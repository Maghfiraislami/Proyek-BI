import streamlit as st
import pandas as pd
from utils.metrics import render_header, render_metric_card
from utils.charts import render_bar_chart, render_line_chart, render_scatter_chart
import plotly.express as px

df = st.session_state.get('df_raw')

col_header, col_filter1, col_filter2 = st.columns([2, 1, 1])
with col_header:
    render_header("ANALISIS ENGAGEMENT", "Analisis Interaksi Pengguna")

with col_filter1:
    cats = sorted(df['category_name'].dropna().unique().tolist()) if 'category_name' in df.columns else []
    selected_cat = st.selectbox("Pilih Kategori", ["Semua"] + cats, key="eng_cat")

with col_filter2:
    st.markdown("<p style='font-size:12px; color:#718096; margin-bottom:5px;'>Periode</p>", unsafe_allow_html=True)
    st.markdown("<p style='font-size:14px; color:#2d3748; font-weight:600;'>01/01/2025 - 31/12/2025</p>", unsafe_allow_html=True)

df_filtered = df.copy()
if selected_cat != "Semua":
    df_filtered = df_filtered[df_filtered['category_name'] == selected_cat]

st.markdown("<br>", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
total_view = df_filtered["view_count"].sum() if "view_count" in df_filtered.columns else 0
total_talk = df_filtered["talk_count"].sum() if "talk_count" in df_filtered.columns else 0
avg_view = df_filtered["view_count"].mean() if "view_count" in df_filtered.columns else 0
avg_talk = df_filtered["talk_count"].mean() if "talk_count" in df_filtered.columns else 0

with k1: render_metric_card("Total View", f"{total_view:,.0f}".replace(",", "."), "Total View Count", "👁️")
with k2: render_metric_card("Total Talk", f"{total_talk:,.0f}".replace(",", "."), "Total Talk Count", "💬")
with k3: render_metric_card("Rata-rata View/Produk", f"{avg_view:,.0f}".replace(",", "."), "", "📊")
with k4: render_metric_card("Rata-rata Talk/Produk", f"{avg_talk:,.0f}".replace(",", "."), "", "📝")

st.markdown("<br>", unsafe_allow_html=True)

c1, c2 = st.columns(2)
with c1:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'name' in df_filtered.columns and 'view_count' in df_filtered.columns:
        top_view = df_filtered.groupby('name')['view_count'].sum().nlargest(10).reset_index()
        top_view = top_view.sort_values(by='view_count', ascending=True)
        top_view['name_short'] = top_view['name'].apply(lambda x: str(x)[:25] + '...')
        top_view['text'] = top_view['view_count'].apply(lambda x: f"{x:,.0f}".replace(',', '.'))
        fig1 = render_bar_chart(top_view, x='view_count', y='name_short', title="Top 10 Produk dengan View Terbanyak", orientation='h', color="#ed8936", text='text')
        st.plotly_chart(fig1, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c2:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'name' in df_filtered.columns and 'talk_count' in df_filtered.columns:
        top_talk = df_filtered.groupby('name')['talk_count'].sum().nlargest(10).reset_index()
        top_talk = top_talk.sort_values(by='talk_count', ascending=True)
        top_talk['name_short'] = top_talk['name'].apply(lambda x: str(x)[:25] + '...')
        top_talk['text'] = top_talk['talk_count'].apply(lambda x: f"{x:,.0f}".replace(',', '.'))
        fig2 = render_bar_chart(top_talk, x='talk_count', y='name_short', title="Top 10 Produk dengan Talk Terbanyak", orientation='h', color="#ed8936", text='text')
        st.plotly_chart(fig2, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

c3, c4 = st.columns(2)
with c3:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'month' in df_filtered.columns and 'view_count' in df_filtered.columns and 'talk_count' in df_filtered.columns:
        trend_eng = df_filtered.groupby('month')[['view_count', 'talk_count']].sum().reset_index()
        month_map = {1:'Jan',2:'Feb',3:'Mar',4:'Apr',5:'Mei',6:'Jun',7:'Jul',8:'Agt',9:'Sep',10:'Okt',11:'Nov',12:'Des'}
        trend_eng['month_str'] = trend_eng['month'].map(month_map)
        trend_melt = pd.melt(trend_eng, id_vars=['month_str'], value_vars=['view_count', 'talk_count'], var_name='Metric', value_name='Count')
        
        fig3 = render_line_chart(trend_melt, x='month_str', y='Count', title="Tren View vs Talk Count", color_col='Metric')
        fig3.update_xaxes(categoryorder='array', categoryarray=list(month_map.values()))
        # Match colors
        fig3.update_traces(line=dict(color="#2ca02c"), selector=dict(name="view_count"))
        fig3.update_traces(line=dict(color="#ed8936"), selector=dict(name="talk_count"))
        st.plotly_chart(fig3, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)

with c4:
    st.markdown("<div class='chart-container'>", unsafe_allow_html=True)
    if 'rating' in df_filtered.columns and 'sold_count' in df_filtered.columns:
        product_rating = df_filtered.groupby('name').agg({'rating': 'mean', 'sold_count': 'sum'}).reset_index()
        bins = [0, 3.9, 4.4, 4.7, 5.0]
        labels = ['< 4.0', '4.0 - 4.4', '4.5 - 4.7', '4.8 - 5.0']
        product_rating['rating_group'] = pd.cut(product_rating['rating'], bins=bins, labels=labels, right=True)
        
        rating_sold = product_rating.groupby('rating_group', observed=True)['sold_count'].sum().reset_index()
        rating_sold = rating_sold.sort_values(by='rating_group', ascending=True)
        rating_sold['text'] = rating_sold['sold_count'].apply(lambda x: f"{x:,.0f}".replace(',', '.'))
        
        fig4 = render_bar_chart(rating_sold, x='sold_count', y='rating_group', title="Rating Group vs Total Penjualan", orientation='h', color="#00AA5B", text='text')
        st.plotly_chart(fig4, use_container_width=True, config={'displayModeBar': False})
    st.markdown("</div>", unsafe_allow_html=True)