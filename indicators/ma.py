import pandas as pd


def calculate_ma(close: pd.Series, window: int) -> pd.Series:
    if close.empty or window <= 0:
        return pd.Series(dtype='float64')
    ma = close.rolling(window=window, min_periods=window).mean()
    ma.name = f'MA{window}'
    return ma
