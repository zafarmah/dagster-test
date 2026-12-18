import requests
from dagster import asset, metadata, op

@asset
def fetch_weather_data(latitude: float, longitude: float) -> dict:
    """Fetch weather data from Open-Meteo API with a configurable timeout."""
    url = f'https://api.open-meteo.com/v1/forecast?latitude={latitude}&longitude={longitude}&current=temperature_2m,precipitation,wind_speed_10m&timezone=GMT'
    response = requests.get(url, timeout=10)
    response.raise_for_status()  # Raises an exception for HTTP errors
    return response.json()

@asset
def normalize_weather_data(weather_data: dict) -> dict:
    """Validate and normalize weather data from the API response."""
    current = weather_data.get('current_weather')
    if not current:
        raise ValueError('Malformed payload: No current_weather data found')
    return {
        'timestamp': current['timestamp'],
        'temperature': current['temperature_2m'],
        'precipitation': current['precipitation'],
        'wind_speed': current['wind_speed_10m']
    }
