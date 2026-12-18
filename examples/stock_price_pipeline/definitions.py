import pandas as pd
from dagster import asset, BuildOutput

@asset
def generate_synthetic_stock_data():
    data = [
        {'symbol': 'AAPL', 'date': '2023-01-01', 'close': 150.0},
        {'symbol': 'AAPL', 'date': '2023-01-02', 'close': 153.0},
        {'symbol': 'GOOGL', 'date': '2023-01-01', 'close': 2800.0},
        {'symbol': 'GOOGL', 'date': '2023-01-02', 'close': 2825.0}
    ]
    return pd.DataFrame(data)

@asset(deps=[generate_synthetic_stock_data])
def validate_stock_data(stocks):
    stocks['date'] = pd.to_datetime(stocks['date'])
    # Validate unique symbol/date pairs and finite positive closes
    unique_count = stocks.drop_duplicates(subset=['symbol', 'date']).shape[0]
    if unique_count != stocks.shape[0]:
        raise ValueError('Duplicate symbol/date pairs detected.')
    if not (stocks['close'] > 0).all():
        raise ValueError('Close prices must be positive.')
    return stocks

@asset(deps=[validate_stock_data])
def calculate_daily_returns(validated_stocks):
    validated_stocks = validated_stocks.sort_values(by=['symbol', 'date'])
    validated_stocks['daily_return'] = validated_stocks.groupby('symbol')['close']
        .pct_change().fillna(0)  # First day return is null
    return validated_stocks[['symbol', 'date', 'daily_return']]