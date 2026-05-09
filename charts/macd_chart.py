import pandas as pd
import plotly.graph_objects as go


def _has_valid_data(series: pd.Series) -> bool:
    return series is not None and len(series.dropna()) > 0


def create_macd_chart(df_index: pd.Index, macd: dict):
    fig = go.Figure()
    
    if _has_valid_data(macd['dif']):
        fig.add_trace(
            go.Scatter(x=df_index, y=macd['dif'], name='DIF',
                      line=dict(color='#FF6B6B', width=1.5))
        )
    
    if _has_valid_data(macd['dea']):
        fig.add_trace(
            go.Scatter(x=df_index, y=macd['dea'], name='DEA',
                      line=dict(color='#4ECDC4', width=1.5))
        )
    
    if _has_valid_data(macd['histogram']):
        colors = ['#EF4444' if (x is not None and pd.notna(x) and x >= 0) else '#22C55E'
                  for x in macd['histogram']]
        fig.add_trace(
            go.Bar(x=df_index, y=macd['histogram'], name='MACD柱',
                   marker_color=colors, opacity=0.6)
        )
    
    fig.add_hline(y=0, line=dict(color='#94A3B8', width=1, dash='dash'))
    
    fig.update_layout(
        title='MACD',
        xaxis_title='日期',
        yaxis_title='MACD',
        height=250,
        xaxis_rangeslider_visible=False,
        template='plotly_white',
        legend=dict(orientation='h', yanchor='bottom', y=1.02, xanchor='right', x=1)
    )
    
    return fig
