from dagster import job, op
import requests
import pandas as pd
import os

@op
def fetch_weather_data() -> pd.DataFrame:
    API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")  # Use environment variable
    ENDPOINT = "http://api.openweathermap.org/data/2.5/weather"
    city = "London"
    
    response = requests.get(ENDPOINT, params={"q": city, "appid": API_KEY})
    data = response.json()
    
    if 'list' not in data:  # Error handling
        raise ValueError("Invalid response structure for weather data")

    return pd.DataFrame(data['list'])  # Adjust according to JSON structure

@op
def fetch_tech_stock_prices() -> pd.DataFrame:
    API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")  # Use environment variable
    ENDPOINT = "https://www.alphavantage.co/query"
    symbols = ['AAPL', 'GOOGL', 'MSFT']  # Example tech stocks
    stock_data = []

    for symbol in symbols:
        response = requests.get(ENDPOINT, params={"function": "TIME_SERIES_DAILY", "symbol": symbol, "apikey": API_KEY})
        data = response.json()
        if 'Time Series (Daily)' not in data:  # Error handling
            raise ValueError(f"Invalid response structure for stock data of {symbol}")
        
        # Process and append data to stock_data
        # ...
        
    return pd.DataFrame(stock_data)  # Combine and transform data as required

@op
def combine_data(weather_data: pd.DataFrame, stock_data: pd.DataFrame) -> pd.DataFrame:
    if 'date' not in weather_data.columns or 'date' not in stock_data.columns:  # Check for date column
        raise ValueError("Date column not found in weather or stock data.")

    # Merge the datasets based on date/time
    combined_data = pd.merge(weather_data, stock_data, on="date", how='outer')  # Adjust as necessary
    return combined_data

@job
def weather_stock_pipeline():
    weather_data = fetch_weather_data()
    stock_data = fetch_tech_stock_prices()
    combined_data = combine_data(weather_data, stock_data)
    # Define storage/handling logic for combined_data