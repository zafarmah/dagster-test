from unittest.mock import patch
from .assets import average_magnitude

@patch('requests.get')
def test_average_magnitude(mock_get):
    mock_get.return_value.json.return_value = {
        'features': [
            {'properties': {'mag': 4.5}},
            {'properties': {'mag': 5.0}},
            {'properties': {'mag': 3.0}},
        ]
    }
    mags = [f['properties']['mag'] for f in mock_get.return_value.json.return_value['features']]
    expected_average = (4.5 + 5.0 + 3.0) / 3
    assert average_magnitude(mags) == expected_average

    # Additional test cases for boundary conditions
    assert average_magnitude([]) == 0  # Test with no magnitudes
    assert average_magnitude([1]) == 1  # Test with one magnitude
