import streamlit as st
import pandas as pd
from utils.metrics import render_header

render_header("INSIGHT & REKOMENDASI", "Temuan Utama dan Rekomendasi Strategis")
st.markdown("<br>", unsafe_allow_html=True)

df = st.session_state.get('df_raw')

if df is not None and not df.empty:
    c1, c2 = st.columns(2)
    
    with c1:
        st.markdown("<h4 style='color:#2d3748; margin-bottom:20px; font-size:16px;'>INSIGHT UTAMA</h4>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style="display:flex; margin-bottom:20px;">
            <div style="background-color:#03AC0E; color:white; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-weight:bold; margin-right:15px; flex-shrink:0;">1</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">Kategori Kebutuhan Sehari-hari Menjadi Penggerak Utama Penjualan</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Kategori Pasta Gigi mencatat total penjualan tertinggi sebesar 37,15 juta unit atau sekitar 13,9% dari total penjualan. Selain itu, kategori Cleanser Wajah dan Body Lotion juga berada pada kelompok kategori dengan penjualan tertinggi. Temuan ini menunjukkan bahwa produk kebutuhan sehari-hari memiliki tingkat permintaan yang stabil dan konsisten sepanjang periode pengamatan.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:20px;">
            <div style="background-color:#03AC0E; color:white; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-weight:bold; margin-right:15px; flex-shrink:0;">2</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">Kategori Teknologi Menghasilkan Revenue Tertinggi</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Meskipun kategori Pasta Gigi mendominasi jumlah unit terjual, kategori Android OS dan iOS menghasilkan revenue tertinggi masing-masing sebesar Rp4,97 triliun dan Rp4,60 triliun. Hal ini menunjukkan bahwa kategori teknologi memiliki nilai transaksi per produk yang jauh lebih tinggi dibandingkan kategori lainnya, sehingga berkontribusi besar terhadap pendapatan platform.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:20px;">
            <div style="background-color:#03AC0E; color:white; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-weight:bold; margin-right:15px; flex-shrink:0;">3</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">Tingkat Kepuasan Pelanggan Berada pada Level yang Sangat Baik</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Rata-rata rating produk sebesar 4,81 dari 5 menunjukkan bahwa mayoritas produk mendapatkan penilaian positif dari pelanggan. Tingginya rating mengindikasikan bahwa kualitas produk dan pengalaman pelanggan secara umum telah memenuhi ekspektasi pasar.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:20px;">
            <div style="background-color:#03AC0E; color:white; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-weight:bold; margin-right:15px; flex-shrink:0;">4</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">Perilaku Konsumen Didominasi oleh Produk dengan Frekuensi Pembelian Tinggi</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Dominasi kategori kebutuhan sehari-hari pada volume penjualan menunjukkan bahwa konsumen cenderung melakukan pembelian berulang (repeat purchase) terhadap produk yang digunakan secara rutin. Temuan ini mengindikasikan bahwa kebutuhan praktis sehari-hari masih menjadi faktor utama yang mendorong aktivitas transaksi pada platform.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:20px;">
            <div style="background-color:#03AC0E; color:white; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-weight:bold; margin-right:15px; flex-shrink:0;">5</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">Diskon Bukan Faktor Utama yang Mendorong Penjualan</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Hasil analisis menunjukkan nilai korelasi antara diskon dan jumlah penjualan sebesar 0,09, yang termasuk kategori hubungan sangat lemah. Temuan ini mengindikasikan bahwa keputusan pembelian konsumen tidak hanya dipengaruhi oleh besarnya diskon, tetapi juga oleh faktor lain seperti kebutuhan produk, reputasi produk, kualitas layanan, dan tingkat kepuasan pelanggan.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown("<h4 style='color:#2d3748; margin-bottom:20px; font-size:16px;'>REKOMENDASI STRATEGIS</h4>", unsafe_allow_html=True)
        
        st.markdown("""
        <div style="display:flex; margin-bottom:30px; align-items:flex-start;">
            <div style="font-size:24px; color:#03AC0E; margin-right:15px;">🛍️</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">1. Mempertahankan Ketersediaan Produk pada Kategori dengan Permintaan Tinggi</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Kategori kebutuhan sehari-hari seperti Pasta Gigi, Cleanser Wajah, dan Body Lotion perlu menjadi prioritas dalam pengelolaan stok karena memiliki kontribusi terbesar terhadap volume penjualan dan berpotensi menghasilkan pembelian berulang.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:30px; align-items:flex-start;">
            <div style="font-size:24px; color:#03AC0E; margin-right:15px;">💰</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">2. Mengoptimalkan Kategori dengan Revenue Tinggi</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Kategori Android OS dan iOS perlu menjadi fokus dalam strategi peningkatan pendapatan melalui program bundling, promosi premium, serta peningkatan layanan pendukung untuk meningkatkan nilai transaksi pelanggan.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:30px; align-items:flex-start;">
            <div style="font-size:24px; color:#03AC0E; margin-right:15px;">⭐</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">3. Menjaga dan Meningkatkan Kualitas Produk</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Tingginya rata-rata rating menunjukkan bahwa kualitas produk menjadi salah satu faktor penting dalam keputusan pembelian. Oleh karena itu, kualitas produk dan layanan perlu dipertahankan agar tingkat kepuasan pelanggan tetap tinggi.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:30px; align-items:flex-start;">
            <div style="font-size:24px; color:#03AC0E; margin-right:15px;">📢</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">4. Mengembangkan Strategi Cross-Selling dan Bundling Produk</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Produk-produk unggulan dari kategori dengan penjualan tinggi dapat dikombinasikan dalam program bundling untuk meningkatkan nilai transaksi dan memperluas peluang pembelian produk lain yang relevan.</p>
            </div>
        </div>
        <div style="display:flex; margin-bottom:30px; align-items:flex-start;">
            <div style="font-size:24px; color:#03AC0E; margin-right:15px;">🚀</div>
            <div>
                <p style="font-size:14px; font-weight:600; color:#2d3748; margin:0 0 4px 0;">5. Mengarahkan Strategi Promosi pada Peningkatan Nilai Produk</p>
                <p style="font-size:13px; color:#4a5568; margin:0;">Karena pengaruh diskon terhadap penjualan relatif rendah, strategi pemasaran sebaiknya tidak hanya berfokus pada pemberian diskon. Upaya promosi dapat diarahkan pada peningkatan kualitas produk, penguatan ulasan pelanggan, personalisasi rekomendasi produk, dan peningkatan pengalaman pengguna.</p>
            </div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("<br><hr style='margin-top:0;'><h4 style='color:#03AC0E; margin-bottom:15px; font-size:16px; text-align:center; font-weight: bold;'>✨ KESIMPULAN</h4>", unsafe_allow_html=True)
    st.markdown("""
    <div style="background: linear-gradient(to right, #f0fdf4, #ffffff); border-left: 5px solid #03AC0E; border-right: 1px solid #edf2f7; border-top: 1px solid #edf2f7; border-bottom: 1px solid #edf2f7; padding: 25px; border-radius: 8px; box-shadow: 0 4px 6px rgba(0,0,0,0.05); text-align: justify;">
        <p style="font-size:14.5px; color:#2d3748; margin:0; line-height: 1.7; font-weight: 500;">
            Berdasarkan hasil analisis Business Intelligence, penjualan pada platform Tokopedia didominasi oleh kategori <span style="color:#03AC0E; font-weight:bold;">kebutuhan sehari-hari</span> yang memiliki tingkat permintaan tinggi dan cenderung menghasilkan pembelian berulang. Di sisi lain, kategori teknologi seperti <span style="color:#03AC0E; font-weight:bold;">Android OS dan iOS</span> memberikan kontribusi revenue terbesar karena memiliki nilai transaksi yang lebih tinggi. Tingkat kepuasan pelanggan yang tercermin dari rata-rata rating sebesar <span style="color:#03AC0E; font-weight:bold;">4,81</span> menunjukkan bahwa kualitas produk menjadi faktor penting dalam keputusan pembelian. Selain itu, pengaruh diskon terhadap penjualan tergolong rendah, sehingga strategi bisnis yang lebih efektif adalah <span style="color:#03AC0E; font-weight:bold;">menjaga kualitas produk, memastikan ketersediaan kategori unggulan, serta mengoptimalkan kategori dengan kontribusi revenue tinggi</span> untuk meningkatkan kinerja bisnis secara berkelanjutan.
        </p>
    </div>
    """, unsafe_allow_html=True)

else:
    st.warning("Data tidak tersedia. Pastikan koneksi database berhasil dan data telah dimuat.")
