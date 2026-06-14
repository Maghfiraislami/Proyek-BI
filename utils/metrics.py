import streamlit as st
import pandas as pd

def get_sparkline_svg(data, color="#00AA5B", width=60, height=20):
    if not data or len(data) < 2: return ""
    max_val = max(data)
    min_val = min(data)
    rng = max_val - min_val if max_val != min_val else 1
    
    points = []
    circles = []
    for i, val in enumerate(data):
        x = (i / (len(data) - 1)) * width
        y = height - ((val - min_val) / rng) * height
        points.append(f"{x},{y}")
        circles.append(f'<circle cx="{x}" cy="{y}" r="1.5" fill="{color}"/>')
    
    pts_str = " ".join(points)
    circles_str = "".join(circles)
    
    return f"""
    <div style="margin-left: auto; flex-shrink: 0; display: flex; align-items: center;">
        <svg width="{width}" height="{height}" viewBox="-2 -2 {width+4} {height+4}" style="overflow:visible">
            <polyline points="{pts_str}" fill="none" stroke="{color}" stroke-width="1.5" stroke-linecap="round" stroke-linejoin="round"/>
            {circles_str}
        </svg>
    </div>
    """

def render_header(title, subtitle):
    """Renders a custom page header."""
    st.html(f"""
    <div class="page-header">
        <div>
            <h1 class="header-title">{title}</h1>
            <p class="header-subtitle">{subtitle}</p>
        </div>
    </div>
    """)

def render_metric_card(title, value, subtitle="", icon="", sparkline_data=None):
    """Renders a Power BI style metric card with side-by-side icon and optional sparkline."""
    
    icon_html = f"""
    <div class="metric-icon-container">
        <span style="font-size:24px;">{icon}</span>
    </div>
    """ if icon else ""
    
    sparkline_html = get_sparkline_svg(sparkline_data) if sparkline_data else ""

    st.html(f"""
    <div class="metric-card">
        {icon_html}
        <div class="metric-content">
            <p class="metric-title">{title}</p>
            <p class="metric-value">{value}</p>
            <p class="metric-subtitle">{subtitle}</p>
        </div>
        {sparkline_html}
    </div>
    """)

def render_table(df, use_index=False):
    """Renders a clean HTML table from a DataFrame."""
    html = df.to_html(index=use_index, classes='dataframe', border=0)
    st.html(html)
