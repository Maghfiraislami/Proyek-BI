import streamlit as st
from utils.metrics import render_header

def get_base64_of_bin_file(bin_file):
    try:
        with open(bin_file, 'rb') as f:
            data = f.read()
        import base64
        return base64.b64encode(data).decode()
    except:
        return ""

render_header("TENTANG DASHBOARD", "Informasi Dashboard")
st.markdown("<br>", unsafe_allow_html=True)

img_ami = get_base64_of_bin_file('assets/ami.png')
img_sherly = get_base64_of_bin_file('assets/sherly.png')
img_giva = get_base64_of_bin_file('assets/giva.png')

c1, c2 = st.columns(2)

with c1:
    # 1. Deskripsi
    st.markdown("""
    <div class="chart-container" style="padding:20px; border-radius:8px;">
        <div style="display:flex; align-items:center; margin-bottom:15px;">
            <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:35px; height:35px; display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:18px; margin-right:15px;">i</div>
            <p style="font-size:16px; font-weight:700; color:#03AC0E; margin:0;">Deskripsi</p>
        </div>
        <p style="font-size:13px; color:#2d3748; text-align:justify; line-height:1.6;">Dashboard Business Intelligence ini dirancang untuk menganalisis performa produk di Tokopedia tahun 2025. Dashboard ini menyajikan berbagai insight terkait penjualan, diskon, kategori, toko, lokasi, engagement, dan kualitas data.</p>
    </div>
    """, unsafe_allow_html=True)
    
    # 2. Sumber Data
    st.markdown("""
    <div class="chart-container" style="padding:20px; border-radius:8px;">
        <div style="display:flex; align-items:center; margin-bottom:15px;">
            <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:35px; height:35px; display:flex; align-items:center; justify-content:center; font-size:18px; margin-right:15px;">🛢️</div>
            <p style="font-size:16px; font-weight:700; color:#03AC0E; margin:0;">Sumber Data</p>
        </div>
        <div style="display:flex; justify-content:space-between; align-items:center;">
            <div>
                <p style="font-size:14px; font-weight:700; color:#2d3748; margin-bottom:10px;">Tokopedia Products 2025.csv</p>
                <ul style='font-size:13px; color:#4a5568; padding-left:20px; margin:0; line-height:1.8;'>
                    <li>1.200 Record</li>
                    <li>36 Kolom</li>
                    <li>Periode: Tahun 2025</li>
                </ul>
            </div>
            <div style="text-align:center;">
                <div style="background-color:#03AC0E; color:white; border-radius:8px; padding:15px 10px; width:60px; font-weight:700;">CSV</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    # 3. Teknologi
    st.markdown("""
    <div class="chart-container" style="padding:20px; border-radius:8px;">
        <div style="display:flex; align-items:center; margin-bottom:20px;">
            <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:35px; height:35px; display:flex; align-items:center; justify-content:center; font-size:16px; margin-right:15px; font-weight:bold;">&lt;/&gt;</div>
            <p style="font-size:16px; font-weight:700; color:#03AC0E; margin:0;">Teknologi yang Digunakan</p>
        </div>
        <div style='display:flex; justify-content:space-between; align-items:flex-start; padding:0 10px;'>
            <div style='text-align:center; flex:1;'>
                <div style='font-size:35px; margin-bottom:5px;'>🐍</div>
                <p style='font-size:12px; font-weight:700; color:#2d3748; margin:0;'>Python</p>
                <p style='font-size:11px; color:#718096; margin:0;'>(ETL)</p>
            </div>
            <div style='text-align:center; flex:1;'>
                <div style='font-size:35px; margin-bottom:5px;'>🗄️</div>
                <p style='font-size:12px; font-weight:700; color:#2d3748; margin:0;'>MySQL</p>
                <p style='font-size:11px; color:#718096; margin:0;'>(Data Warehouse)</p>
            </div>
            <div style='text-align:center; flex:1;'>
                <div style='font-size:35px; margin-bottom:5px;'>🚀</div>
                <p style='font-size:12px; font-weight:700; color:#2d3748; margin:0;'>Streamlit</p>
                <p style='font-size:11px; color:#718096; margin:0;'>(Dashboard)</p>
            </div>
            <div style='text-align:center; flex:1;'>
                <div style='font-size:35px; margin-bottom:5px;'>📊</div>
                <p style='font-size:12px; font-weight:700; color:#2d3748; margin:0;'>Plotly</p>
                <p style='font-size:11px; color:#718096; margin:0;'>(Visualization)</p>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)

with c2:
    st.html(f"""
    <div style="background-color:white; padding:20px; border-radius:8px; border:1px solid #e2e8f0; box-shadow:0 1px 2px rgba(0,0,0,0.05); margin-bottom:15px;">
        <div style="display:flex; align-items:center; margin-bottom:20px;">
            <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:35px; height:35px; display:flex; align-items:center; justify-content:center; font-size:18px; margin-right:15px;">👥</div>
            <p style="font-size:16px; font-weight:700; color:#03AC0E; margin:0;">Tim Pengembang</p>
        </div>
        
        <div style="display:flex; align-items:center; margin-bottom:20px; border-bottom:1px dashed #e2e8f0; padding-bottom:15px;">
            <img src="data:image/png;base64,{img_sherly}" style="width:90px; height:90px; border-radius:50%; margin-right:25px; flex-shrink:0;">
            <div>
                <div style="display:flex; align-items:center; margin-bottom:5px;">
                    <div style="background-color:#03AC0E; color:white; border-radius:50%; width:20px; height:20px; display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:11px; margin-right:8px;">1</div>
                    <span style="font-size:12px; color:#03AC0E; font-weight:700;">Anggota</span>
                </div>
                <p style="font-size:15px; font-weight:700; color:#2d3748; margin:0;">Maghfira Islami</p>
                <p style="font-size:13px; color:#718096; margin:0;">2311521010</p>
            </div>
        </div>
        
        <div style="display:flex; align-items:center; margin-bottom:20px; border-bottom:1px dashed #e2e8f0; padding-bottom:15px;">
            <img src="data:image/png;base64,{img_ami}" style="width:90px; height:90px; border-radius:50%; margin-right:25px; flex-shrink:0;">
            <div>
                <div style="display:flex; align-items:center; margin-bottom:5px;">
                    <div style="background-color:#03AC0E; color:white; border-radius:50%; width:20px; height:20px; display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:11px; margin-right:8px;">2</div>
                    <span style="font-size:12px; color:#03AC0E; font-weight:700;">Anggota</span>
                </div>
                <p style="font-size:15px; font-weight:700; color:#2d3748; margin:0;">Sherly Ayuma Putri</p>
                <p style="font-size:13px; color:#718096; margin:0;">2311521018</p>
            </div>
        </div>
        
        <div style="display:flex; align-items:center;">
            <img src="data:image/png;base64,{img_giva}" style="width:90px; height:90px; border-radius:50%; margin-right:25px; flex-shrink:0;">
            <div>
                <div style="display:flex; align-items:center; margin-bottom:5px;">
                    <div style="background-color:#03AC0E; color:white; border-radius:50%; width:20px; height:20px; display:flex; align-items:center; justify-content:center; font-weight:bold; font-size:11px; margin-right:8px;">3</div>
                    <span style="font-size:12px; color:#03AC0E; font-weight:700;">Anggota</span>
                </div>
                <p style="font-size:15px; font-weight:700; color:#2d3748; margin:0;">Giva Gusliana</p>
                <p style="font-size:13px; color:#718096; margin:0;">2311523022</p>
            </div>
        </div>
    </div>
    """)
    
    # 5. Dosen Pengampu dkk
    st.markdown("""
    <div class="chart-container" style="padding:15px 20px; border-radius:8px; margin-bottom:10px; display:flex; align-items:center;">
        <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-size:16px; margin-right:15px; flex-shrink:0;">🎓</div>
        <div>
            <p style="font-size:13px; font-weight:700; color:#03AC0E; margin:0;">Dosen Pengampu</p>
            <p style="font-size:12px; color:#2d3748; margin:0;">Ullya Mega Wahyuni, M.Kom</p>
        </div>
    </div>
    
    <div class="chart-container" style="padding:15px 20px; border-radius:8px; margin-bottom:10px; display:flex; align-items:flex-start;">
        <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-size:16px; margin-right:15px; flex-shrink:0;">🛢️</div>
        <div>
            <p style="font-size:13px; font-weight:700; color:#03AC0E; margin:0;">Tentang Dataset</p>
            <p style="font-size:11px; color:#2d3748; margin:0; line-height:1.4;">Dataset ini berisi informasi produk, harga, diskon, kategori, performa toko, view count, talk count, dan informasi lainnya yang dikumpulkan dari tahun 2025.</p>
        </div>
    </div>
    
    <div class="chart-container" style="padding:15px 20px; border-radius:8px; margin-bottom:15px; display:flex; align-items:center;">
        <div style="background-color:#e6f6ec; color:#03AC0E; border-radius:50%; width:30px; height:30px; display:flex; align-items:center; justify-content:center; font-size:16px; margin-right:15px; flex-shrink:0;">📅</div>
        <div>
            <p style="font-size:13px; font-weight:700; color:#03AC0E; margin:0;">Terakhir Update</p>
            <p style="font-size:12px; color:#2d3748; margin:0;">27 Mei 2025 14:30:00</p>
        </div>
    </div>
    """, unsafe_allow_html=True)


