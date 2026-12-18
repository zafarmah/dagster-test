from dagster import execute_pipeline
from definitions import fetch_weather_data, normalize_weather_data

def test_fetch_weather_data(mocker):
    mock_response = {
        'current_weather': {
            'timestamp': 1662077115,
            'temperature_2m': 20,
            'precipitation': 0,
            'wind_speed_10m': 5
        }
    }
    mocker.patch('requests.get').return_value.json.return_value = mock_response
    result = fetch_weather_data(12.34, 56.78)
    assert result == mock_response


def test_normalize_weather_data():
    sample_data = {
        'current_weather': {
            'timestamp': 1662077115,
            'temperature_2m': 20,
            'precipitation': 0,
            'wind_speed_10m': 5
        }
    }
    normalized = normalize_weather_data(sample_data)
    assert normalized['timestamp'] == 1662077115
    assert normalized['temperature'] == 20
    assert normalized['precipitation'] == 0
    assert normalized['wind_speed'] == 5
