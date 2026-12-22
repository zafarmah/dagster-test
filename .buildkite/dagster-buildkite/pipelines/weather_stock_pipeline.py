from dagster import job, op
import requests
import pandas as pd
from datetime import datetime, timedelta

@op
def fetch_weather_data() -> pd.DataFrame:
    API_KEY = "your_openweathermap_api_key"
    ENDPOINT = "http://api.openweathermap.org/data/2.5/weather"
    city = "London"
    
    response = requests.get(ENDPOINT, params={"q": city, "appid": API_KEY})
    data = response.json()
    
    # Process the JSON as per your requirements
    return pd.DataFrame(data['list'])  # Adjust according to JSON structure

@op
def fetch_tech_stock_prices() -> pd.DataFrame:
    API_KEY = "your_alpha_vantage_api_key"
    ENDPOINT = "https://www.alphavantage.co/query"
    symbols = ['AAPL', 'GOOGL', 'MSFT']  # Example tech stocks
    stock_data = []

    for symbol in symbols:
        response = requests.get(ENDPOINT, params={"function": "TIME_SERIES_DAILY", "symbol": symbol, "apikey": API_KEY})
        data = response.json()
        # Process and append data
        # ...

    return pd.DataFrame(stock_data)  # Combine and transform data as required

@op
def combine_data(weather_data: pd.DataFrame, stock_data: pd.DataFrame) -> pd.DataFrame:
    # Merge the datasets based on date/time
    combined_data = pd.merge(weather_data, stock_data, on="date")  # Adjust as necessary
    return combined_data

@job
def weather_stock_pipeline():
    weather_data = fetch_weather_data()
    stock_data = fetch_tech_stock_prices()
    combined_data = combine_data(weather_data, stock_data)
    # Define storage/handling logic for combined_data