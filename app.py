import streamlit as st
import yfinance as yf
from datetime import datetime, timedelta
import pandas as pd

from indicators import calculate_ma, calculate_bollinger, calculate_macd, calculate_rsi
from charts import create_main_chart, create_volume_chart, create_macd_chart, create_rsi_chart


def fetch_stock_data(ticker: str, start: datetime, end: datetime) -> pd.DataFrame:
    try:
        data = yf.download(ticker, start=start, end=end, progress=False)
        if data.empty:
            st.error(f"无法获取 {ticker} 的数据，请检查股票代码是否正确。")
            return None
        if isinstance(data.columns, pd.MultiIndex):
            data.columns = data.columns.get_level_values(0)
        return data
    except Exception as e:
        st.error(f"获取数据时出错: {str(e)}")
        return None


def main():
    st.set_page_config(page_title="股票技术分析平台", layout="wide", page_icon="📈")
    
    st.title("📈 股票技术分析平台")
    st.markdown("---")
    
    with st.sidebar:
        st.header("📊 数据设置")
        
        ticker = st.text_input("股票代码 (Ticker)", value="AAPL",
                              help="例如: AAPL (苹果), GOOGL (谷歌), TSLA (特斯拉)")
        
        today = datetime.now()
        one_year_ago = today - timedelta(days=365)
        
        col1, col2 = st.columns(2)
        with col1:
            start_date = st.date_input("开始日期", value=one_year_ago,
                                      max_value=today - timedelta(days=1))
        with col2:
            end_date = st.date_input("结束日期", value=today,
                                    max_value=today)
        
        st.markdown("---")
        st.header("⚙️ 指标参数")
        
        with st.expander("移动平均线 (MA)", expanded=True):
            ma5_window = st.slider("MA5 周期", min_value=2, max_value=30, value=5)
            ma20_window = st.slider("MA20 周期", min_value=5, max_value=60, value=20)
            ma60_window = st.slider("MA60 周期", min_value=20, max_value=120, value=60)
        
        with st.expander("布林带 (Bollinger)", expanded=True):
            bb_window = st.slider("布林带周期", min_value=5, max_value=50, value=20)
            bb_std = st.slider("标准差倍数", min_value=1.0, max_value=3.0, value=2.0, step=0.1)
        
        with st.expander("MACD", expanded=True):
            macd_fast = st.slider("快线周期", min_value=5, max_value=30, value=12)
            macd_slow = st.slider("慢线周期", min_value=10, max_value=60, value=26)
            macd_signal = st.slider("信号线周期", min_value=3, max_value=20, value=9)
        
        with st.expander("RSI", expanded=True):
            rsi_window = st.slider("RSI 周期", min_value=5, max_value=30, value=14)
            rsi_overbought = st.slider("超买线", min_value=60, max_value=90, value=70)
            rsi_oversold = st.slider("超卖线", min_value=10, max_value=40, value=30)
        
        st.markdown("---")
        st.caption("💡 调整参数后图表会自动更新")
    
    if start_date >= end_date:
        st.error("开始日期必须早于结束日期")
        return
    
    with st.spinner("正在获取股票数据..."):
        df = fetch_stock_data(ticker.upper(), start_date, end_date)
    
    if df is None or df.empty:
        return
    
    if 'Close' in df.columns:
        close_series = df['Close'].squeeze()
    else:
        close_series = df.iloc[:, 3].squeeze()
    
    with st.spinner("正在计算技术指标..."):
        ma5 = calculate_ma(close_series, ma5_window)
        ma20 = calculate_ma(close_series, ma20_window)
        ma60 = calculate_ma(close_series, ma60_window)
        bollinger = calculate_bollinger(close_series, bb_window, bb_std)
        macd = calculate_macd(close_series, macd_fast, macd_slow, macd_signal)
        rsi = calculate_rsi(close_series, rsi_window)
    
    with st.spinner("正在生成图表..."):
        fig_main = create_main_chart(df, ma5, ma20, ma60, bollinger)
        fig_volume = create_volume_chart(df)
        fig_macd = create_macd_chart(df.index, macd)
        fig_rsi = create_rsi_chart(df.index, rsi, rsi_overbought, rsi_oversold)
    
    st.success(f"✅ 数据加载完成: {ticker.upper()} ({len(df)} 条记录)")
    
    st.plotly_chart(fig_main, use_container_width=True)
    st.plotly_chart(fig_volume, use_container_width=True)
    st.plotly_chart(fig_macd, use_container_width=True)
    st.plotly_chart(fig_rsi, use_container_width=True)
    
    with st.expander("📋 查看原始数据", expanded=False):
        st.dataframe(df, use_container_width=True)
    
    st.markdown("---")
    st.caption("数据来源: Yahoo Finance | 仅供学习参考")


if __name__ == "__main__":
    main()
