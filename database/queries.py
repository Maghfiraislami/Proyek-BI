import pandas as pd
import streamlit as st
from database.connection import engine

@st.cache_data(ttl=3600)
def load_data():
    query = """
    SELECT
        fp.*,
        dp.name,
        dp.product_condition,
        dk.category_name,
        dt.shop_name,
        dt.shop_city,
        dt.shop_reputation,
        dw.year,
        dw.month,
        dw.snapshot_date

    FROM fact_performa_produk fp

    LEFT JOIN dim_produk dp
        ON fp.product_key = dp.product_key

    LEFT JOIN dim_kategori dk
        ON fp.category_key = dk.category_key

    LEFT JOIN dim_toko dt
        ON fp.shop_key = dt.shop_key

    LEFT JOIN dim_waktu dw
        ON fp.time_key = dw.time_key
    """

    return pd.read_sql(query, engine)
