import pytest
import pandas as pd
from indicators.ma import calculate_ma


class TestCalculateMA:
    def test_ma_basic(self):
        data = pd.Series([1.0, 2.0, 3.0, 4.0, 5.0, 6.0])
        result = calculate_ma(data, window=3)
        assert result.name == 'MA3'
        assert pd.isna(result.iloc[0])
        assert pd.isna(result.iloc[1])
        assert result.iloc[2] == pytest.approx(2.0)
        assert result.iloc[3] == pytest.approx(3.0)
        assert result.iloc[4] == pytest.approx(4.0)
        assert result.iloc[5] == pytest.approx(5.0)

    def test_ma_window_larger_than_data(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_ma(data, window=5)
        assert result.isna().all()

    def test_ma_empty_input(self):
        data = pd.Series(dtype='float64')
        result = calculate_ma(data, window=5)
        assert result.empty

    def test_ma_window_zero(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_ma(data, window=0)
        assert result.empty

    def test_ma_negative_window(self):
        data = pd.Series([1.0, 2.0, 3.0])
        result = calculate_ma(data, window=-2)
        assert result.empty
