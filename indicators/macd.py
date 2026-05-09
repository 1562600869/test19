import pandas as pd


def _ema(series: pd.Series, window: int) -> pd.Series:
    return series.ewm(span=window, adjust=False, min_periods=window).mean()


def calculate_macd(close: pd.Series, fast: int = 12, slow: int = 26, signal: int = 9):
    if close.empty or fast <= 0 or slow <= 0 or signal <= 0 or fast >= slow:
        empty = pd.Series(dtype='float64')
        return {'dif': empty, 'dea': empty, 'histogram': empty}
    
    ema_fast = _ema(close, fast)
    ema_slow = _ema(close, slow)
    
    dif = ema_fast - ema_slow
    dea = _ema(dif, signal)
    histogram = 2 * (dif - dea)
    
    dif.name = 'DIF'
    dea.name = 'DEA'
    histogram.name = 'MACD_HIST'
    
    return {'dif': dif, 'dea': dea, 'histogram': histogram}
