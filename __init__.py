from dagster import Definitions
from .weather_asset import fetch_weather_data
from .stock_prices_asset import fetch_stock_data
from .aggregate_data_asset import aggregate_weather_and_stock

definitions = Definitions(
    assets=[fetch_weather_data, fetch_stock_data, aggregate_weather_and_stock],
    schedules=[]  # Define schedules if needed
)
