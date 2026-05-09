import pandas as pd
import plotly.graph_objects as go
from plotly.subplots import make_subplots


def _has_valid_data(series: pd.Series) -> bool:
    return series is not None and len(series.dropna()) > 0


def create_main_chart(df: pd.DataFrame, ma5=None, ma20=None, ma60=None, bollinger=None):
    fig = make_subplots(rows=1, cols=1)
    
    fig.add_trace(
        go.Candlestick(
            x=df.index,
            open=df['Open'],
            high=df['High'],
            low=df['Low'],
            close=df['Close'],
            name='K线',
            increasing_line_color='#FF6B6B',
            decreasing_line_color='#4ECDC4'
        ),
        row=1, col=1
    )
    
    if _has_valid_data(ma5):
        fig.add_trace(
            go.Scatter(x=df.index, y=ma5, name='MA5', line=dict(color='#FFD93D', width=1.5)),
            row=1, col=1
        )
    
    if _has_valid_data(ma20):
        fig.add_trace(
            go.Scatter(x=df.index, y=ma20, name='MA20', line=dict(color='#6BCB77', width=1.5)),
            row=1, col=1
        )
    
    if _has_valid_data(ma60):
        fig.add_trace(
            go.Scatter(x=df.index, y=ma60, name='MA60', line=dict(color='#A855F7', width=1.5)),
            row=1, col=1
        )
    
    if bollinger is not None:
        if _has_valid_data(bollinger['middle']):
            fig.add_trace(
                go.Scatter(x=df.index, y=bollinger['middle'], name='BB_MID',
                          line=dict(color='#3B82F6', width=1.2, dash='dot')),
                row=1, col=1
            )
        if _has_valid_data(bollinger['upper']):
            fig.add_trace(
                go.Scatter(x=df.index, y=bollinger['upper'], name='BB_UPPER',
                          line=dict(color='#3B82F6', width=1.2, dash='dot')),
                row=1, col=1
            )
        if _has_valid_data(bollinger['lower']):
            fig.add_trace(
                go.Scatter(x=df.index, y=bollinger['lower'], name='BB_LOWER',
                          line=dict(color='#3B82F6', width=1.2, dash='dot')),
                row=1, col=1
            )
    
    fig.update_layout(
        title='价格 / K线 / MA / 布林带',
        xaxis_title='日期',
        yaxis_title='价格',
        height=500,
        xaxis_rangeslider_visible=False,
        template='plotly_white',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig
