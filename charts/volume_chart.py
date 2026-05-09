import pandas as pd
import plotly.graph_objects as go


def create_volume_chart(df: pd.DataFrame):
    colors = ['#FF6B6B' if df['Close'].iloc[i] >= df['Open'].iloc[i] else '#4ECDC4'
              for i in range(len(df))]
    
    fig = go.Figure()
    fig.add_trace(
        go.Bar(x=df.index, y=df['Volume'], name='成交量', marker_color=colors, opacity=0.7)
    )
    
    fig.update_layout(
        title='成交量',
        xaxis_title='日期',
        yaxis_title='成交量',
        height=200,
        xaxis_rangeslider_visible=False,
        template='plotly_white'
    )
    
    return fig
