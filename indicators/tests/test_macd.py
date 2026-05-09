import pytest
import pandas as pd
from indicators.macd import calculate_macd


class TestCalculateMACD:
    def test_macd_basic(self):
        prices = [10.0] * 30
        data = pd.Series(prices)
        result = calculate_macd(data, fast=3, slow=5, signal=2)
        
        assert 'dif' in result
        assert 'dea' in result
        assert 'histogram' in result
        assert result['dif'].name == 'DIF'
        assert result['dea'].name == 'DEA'
        assert result['histogram'].name == 'MACD_HIST'

    def test_macd_constant_price(self):
        prices = [100.0] * 100
        data = pd.Series(prices)
        result = calculate_macd(data, fast=12, slow=26, signal=9)
        
        non_na = result['dif'].dropna()
        if len(non_na) > 0:
            assert (non_na == 0).all() or (non_na.abs() < 1e-10).all()

    def test_macd_empty_input(self):
        data = pd.Series(dtype='float64')
        result = calculate_macd(data, fast=12, slow=26, signal=9)
        assert result['dif'].empty
        assert result['dea'].empty
        assert result['histogram'].empty

    def test_macd_invalid_fast_ge_slow(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_macd(data, fast=26, slow=12, signal=9)
        assert result['dif'].empty

    def test_macd_invalid_window(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_macd(data, fast=0, slow=26, signal=9)
        assert result['dif'].empty
