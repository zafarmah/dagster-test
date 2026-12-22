from dagster import job, op
import requests
import pandas as pd
import os
import logging
import time

# Configure logging
logging.basicConfig(level=logging.INFO)

@op
def fetch_weather_data() -> pd.DataFrame:
    API_KEY = os.getenv("OPENWEATHERMAP_API_KEY")
    if API_KEY is None:
        logging.error("OpenWeatherMap API key is not set in the environment.")
        raise EnvironmentError("OpenWeatherMap API key is required.")
    
    ENDPOINT = "http://api.openweathermap.org/data/2.5/weather"
    city = "London"

    response = requests.get(ENDPOINT, params={"q": city, "appid": API_KEY})
    data = response.json()
    
    if not isinstance(data, dict) or 'list' not in data:  # Enhanced error handling
        logging.error("Invalid response structure for weather data: %s", data)
        raise ValueError("Invalid response structure for weather data")

    return pd.DataFrame(data['list'])

@op
def fetch_tech_stock_prices() -> pd.DataFrame:
    API_KEY = os.getenv("ALPHA_VANTAGE_API_KEY")
    if API_KEY is None:
        logging.error("Alpha Vantage API key is not set in the environment.")
        raise EnvironmentError("Alpha Vantage API key is required.")
    
    ENDPOINT = "https://www.alphavantage.co/query"
    symbols = ['AAPL', 'GOOGL', 'MSFT']
    stock_data = []

    for symbol in symbols:
        for attempt in range(3):  # Retry mechanism
            try:
                response = requests.get(ENDPOINT, params={"function": "TIME_SERIES_DAILY", "symbol": symbol, "apikey": API_KEY})
                data = response.json()
                if 'Time Series (Daily)' not in data:
                    logging.error("Invalid response structure for stock data of %s: %s", symbol, data)
                    raise ValueError(f"Invalid response structure for stock data of {symbol}")
                
                # Process and append data to stock_data
                # ... (processing logic here)
                break  # Exit retry loop on success
            except Exception as e:
                logging.warning("Attempt %d for %s failed: %s", attempt + 1, symbol, e)
                time.sleep(1)  # Wait before retrying

    return pd.DataFrame(stock_data)

@op
def combine_data(weather_data: pd.DataFrame, stock_data: pd.DataFrame) -> pd.DataFrame:
    if 'date' not in weather_data.columns or 'date' not in stock_data.columns:
        raise ValueError("Date column not found in weather or stock data.")

    # Validate date formats
    if not pd.to_datetime(weather_data['date'], errors='coerce').notnull().all():
        raise ValueError("Date format in weather data is invalid.")
    
    if not pd.to_datetime(stock_data['date'], errors='coerce').notnull().all():
        raise ValueError("Date format in stock data is invalid.")
    
    combined_data = pd.merge(weather_data, stock_data, on="date", how='outer', validate='one_to_one')
    
    return combined_data

@job
def weather_stock_pipeline():
    weather_data = fetch_weather_data()
    stock_data = fetch_tech_stock_prices()
    combined_data = combine_data(weather_data, stock_data)