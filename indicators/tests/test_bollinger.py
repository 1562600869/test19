import pytest
import pandas as pd
from indicators.bollinger import calculate_bollinger


class TestCalculateBollinger:
    def test_bollinger_basic(self):
        data = pd.Series([10.0, 10.0, 10.0, 10.0, 10.0])
        result = calculate_bollinger(data, window=3, std_dev=2.0)
        
        assert 'middle' in result
        assert 'upper' in result
        assert 'lower' in result
        assert result['middle'].name == 'BB_MID'
        assert result['upper'].name == 'BB_UPPER'
        assert result['lower'].name == 'BB_LOWER'
        
        assert pd.isna(result['middle'].iloc[0])
        assert pd.isna(result['middle'].iloc[1])
        assert result['middle'].iloc[2] == 10.0
        assert result['middle'].iloc[3] == 10.0
        assert result['middle'].iloc[4] == 10.0
        
        assert result['upper'].iloc[2] == 10.0
        assert result['lower'].iloc[2] == 10.0

    def test_bollinger_std_dev(self):
        data = pd.Series([8.0, 9.0, 10.0, 11.0, 12.0])
        result = calculate_bollinger(data, window=3, std_dev=1.0)
        
        assert result['middle'].iloc[2] == pytest.approx(9.0)
        assert result['upper'].iloc[2] > result['middle'].iloc[2]
        assert result['lower'].iloc[2] < result['middle'].iloc[2]

    def test_bollinger_empty_input(self):
        data = pd.Series(dtype='float64')
        result = calculate_bollinger(data, window=20, std_dev=2.0)
        assert result['middle'].empty
        assert result['upper'].empty
        assert result['lower'].empty

    def test_bollinger_invalid_window(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_bollinger(data, window=0, std_dev=2.0)
        assert result['middle'].empty

    def test_bollinger_invalid_std_dev(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_bollinger(data, window=20, std_dev=0)
        assert result['middle'].empty
