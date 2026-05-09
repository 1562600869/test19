import pandas as pd


def calculate_rsi(close: pd.Series, window: int = 14) -> pd.Series:
    if close.empty or window <= 1:
        return pd.Series(dtype='float64')
    
    delta = close.diff()
    
    gain = delta.copy()
    loss = delta.copy()
    gain[gain < 0] = 0
    loss[loss > 0] = 0
    loss = loss.abs()
    
    avg_gain = gain.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()
    avg_loss = loss.ewm(alpha=1 / window, adjust=False, min_periods=window).mean()
    
    rs = avg_gain / avg_loss
    rsi = 100 - (100 / (1 + rs))
    rsi.name = f'RSI{window}'
    
    return rsi
