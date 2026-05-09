import pandas as pd
import plotly.graph_objects as go


def create_rsi_chart(df_index: pd.Index, rsi: pd.Series, overbought: int = 70, oversold: int = 30):
    fig = go.Figure()
    
    fig.add_hrect(y0=0, y1=oversold, line_width=0, fillcolor='#DCFCE7', opacity=0.5)
    fig.add_hrect(y0=overbought, y1=100, line_width=0, fillcolor='#FEE2E2', opacity=0.5)
    
    fig.add_trace(
        go.Scatter(x=df_index, y=rsi, name='RSI',
                  line=dict(color='#8B5CF6', width=2))
    )
    
    fig.add_hline(y=oversold, line=dict(color='#22C55E', width=1, dash='dash'))
    fig.add_hline(y=50, line=dict(color='#94A3B8', width=1, dash='dash'))
    fig.add_hline(y=overbought, line=dict(color='#EF4444', width=1, dash='dash'))
    
    fig.update_layout(
        title=f'RSI (超买{overbought} / 超卖{oversold})',
        xaxis_title='日期',
        yaxis_title='RSI',
        height=250,
        yaxis=dict(range=[0, 100]),
        xaxis_rangeslider_visible=False,
        template='plotly_white'
    )
    
    return fig
