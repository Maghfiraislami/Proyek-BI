import plotly.express as px

def apply_default_layout(fig):
    """Applies clean Power BI-like styling to Plotly charts."""
    fig.update_layout(
        plot_bgcolor='rgba(0,0,0,0)',
        paper_bgcolor='rgba(0,0,0,0)',
        margin=dict(l=10, r=10, t=30, b=10),
        xaxis=dict(showgrid=True, gridcolor='#edf2f7', zeroline=False, title_font=dict(size=11), tickfont=dict(size=10)),
        yaxis=dict(showgrid=True, gridcolor='#edf2f7', zeroline=False, title_font=dict(size=11), tickfont=dict(size=10)),
        font=dict(color='#4a5568', family="sans-serif"),
        title_font=dict(size=14, color='#2d3748', family="sans-serif"),
        title_x=0.0, # Left align title
        showlegend=True,
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1)
    )
    return fig

def render_bar_chart(df, x, y, title, orientation='v', color='#03AC0E', text=None):
    fig = px.bar(df, x=x, y=y, orientation=orientation, title=title, text=text)
    fig.update_traces(marker_color=color)
    if text:
        fig.update_traces(textposition='outside', textfont=dict(size=10))
    
    if orientation == 'h':
        fig.update_layout(
            yaxis=dict(showgrid=False, automargin=True, title=None),
            xaxis=dict(showgrid=True, title=None),
            bargap=0.2
        )
    else:
        fig.update_layout(
            xaxis=dict(showgrid=False, title=None),
            yaxis=dict(showgrid=True, title=None)
        )
        
    return apply_default_layout(fig)

def render_line_chart(df, x, y, title, color='#03AC0E', color_col=None):
    if color_col:
        fig = px.line(df, x=x, y=y, color=color_col, title=title, markers=True)
    else:
        fig = px.line(df, x=x, y=y, title=title, markers=True)
        fig.update_traces(line_color=color, marker=dict(size=6, color=color))
    fig.update_layout(
        xaxis=dict(showgrid=False, title=None),
        yaxis=dict(showgrid=True, rangemode='tozero', title=None)
    )
    return apply_default_layout(fig)

def render_donut_chart(df, names, values, title):
    fig = px.pie(df, names=names, values=values, title=title, hole=0.6)
    fig.update_traces(textposition='inside', textinfo='percent', insidetextfont=dict(color='white'))
    fig = apply_default_layout(fig)
    # Override legend to be below the chart to save horizontal space
    fig.update_layout(
        legend=dict(orientation="h", yanchor="top", y=-0.1, xanchor="center", x=0.5),
        margin=dict(t=40, b=40, l=10, r=10)
    )
    return fig

def render_scatter_chart(df, x, y, title, color='#03AC0E', size=None):
    fig = px.scatter(df, x=x, y=y, title=title, size=size)
    fig.update_traces(marker=dict(color=color, opacity=0.7))
    return apply_default_layout(fig)

def render_treemap(df, path, values, title, text_col=None):
    if text_col:
        fig = px.treemap(df, path=path, values=values, title=title, custom_data=[text_col])
        fig.update_traces(texttemplate="%{label}<br>%{customdata[0]}")
    else:
        fig = px.treemap(df, path=path, values=values, title=title)
        fig.update_traces(textinfo="label+value")
    fig = apply_default_layout(fig)
    fig.update_layout(margin=dict(t=40, b=10, l=10, r=10))
    return fig
