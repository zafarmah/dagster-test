import pytest
import pandas as pd
from definitions import generate_synthetic_stock_data, validate_stock_data, calculate_daily_returns

def test_generate_synthetic_stock_data():
    data = generate_synthetic_stock_data()
    assert data.shape[0] == 4
    assert set(data['symbol']).issubset({'AAPL', 'GOOGL'})

def test_validate_stock_data_duplicates():
    data = pd.DataFrame([
        {'symbol': 'AAPL', 'date': '2023-01-01', 'close': 150.0},
        {'symbol': 'AAPL', 'date': '2023-01-01', 'close': 153.0}
    ])
    with pytest.raises(ValueError, match='Duplicate symbol/date pairs detected.'):
        validate_stock_data(data)

def test_validate_stock_data_invalid_closes():
    data = pd.DataFrame([
        {'symbol': 'AAPL', 'date': '2023-01-01', 'close': -150.0}
    ])
    with pytest.raises(ValueError, match='Close prices must be positive.'):
        validate_stock_data(data)

@pytest.fixture
def valid_data():
    return pd.DataFrame([
        {'symbol': 'AAPL', 'date': '2023-01-01', 'close': 150.0},
        {'symbol': 'AAPL', 'date': '2023-01-02', 'close': 153.0},
        {'symbol': 'GOOGL', 'date': '2023-01-01', 'close': 2800.0},
        {'symbol': 'GOOGL', 'date': '2023-01-02', 'close': 2825.0}
    ])

def test_calculate_daily_returns(valid_data):
    validated_data = validate_stock_data(valid_data)
    results = calculate_daily_returns(validated_data)
    assert results['daily_return'].iloc[0] == 0.0  # First entry should be 0
    assert results['daily_return'].iloc[1] == pytest.approx(0.02)
    assert results['daily_return'].iloc[3] == pytest.approx(0.00893)
