import pandas as pd


def calculate_bollinger(close: pd.Series, window: int = 20, std_dev: float = 2.0):
    if close.empty or window <= 0 or std_dev <= 0:
        empty = pd.Series(dtype='float64')
        return {'middle': empty, 'upper': empty, 'lower': empty}
    
    middle = close.rolling(window=window, min_periods=window).mean()
    std = close.rolling(window=window, min_periods=window).std(ddof=0)
    
    upper = middle + std_dev * std
    lower = middle - std_dev * std
    
    middle.name = 'BB_MID'
    upper.name = 'BB_UPPER'
    lower.name = 'BB_LOWER'
    
    return {'middle': middle, 'upper': upper, 'lower': lower}
