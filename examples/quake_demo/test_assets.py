from unittest.mock import patch
from .assets import average_magnitude

@patch('requests.get')
def test_average_magnitude(mock_get):
    mock_get.return_value.json.return_value = {
        "features": [
            {"properties": {"mag": 4.5}},
            {"properties": {"mag": 5.0}},
            {"properties": {"mag": 3.0}},
        ]
    }
    mags = [f["properties"]["mag"] for f in mock_get.return_value.json.return_value["features"]]
    assert average_magnitude(mags) > 0
