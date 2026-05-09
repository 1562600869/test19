import pytest
import pandas as pd
from indicators.rsi import calculate_rsi


class TestCalculateRSI:
    def test_rsi_constant_price(self):
        prices = [100.0] * 30
        data = pd.Series(prices)
        result = calculate_rsi(data, window=5)
        
        non_na = result.dropna()
        if len(non_na) > 0:
            assert (non_na == 50).all()

    def test_rsi_rising_price(self):
        prices = [10 + i for i in range(30)]
        data = pd.Series(prices)
        result = calculate_rsi(data, window=5)
        
        non_na = result.dropna()
        if len(non_na) > 0:
            assert (non_na > 50).all()
            assert (non_na <= 100).all()

    def test_rsi_falling_price(self):
        prices = [100 - i for i in range(30)]
        data = pd.Series(prices)
        result = calculate_rsi(data, window=5)
        
        non_na = result.dropna()
        if len(non_na) > 0:
            assert (non_na < 50).all()
            assert (non_na >= 0).all()

    def test_rsi_empty_input(self):
        data = pd.Series(dtype='float64')
        result = calculate_rsi(data, window=14)
        assert result.empty

    def test_rsi_invalid_window(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_rsi(data, window=1)
        assert result.empty
