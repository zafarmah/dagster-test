import pandas as pd
from dagster import job
from dagster_buildkite.pipelines.earthquake_pipeline import clean_earthquake_data, aggregate_earthquake_data
from unittest.mock import patch

@patch('dagster_buildkite.pipelines.earthquake_pipeline.fetch_earthquake_data')
def test_clean_earthquake_data(mock_fetch):
    mock_fetch.return_value = {'features': [{'id': '1', 'properties': {'time': 1609459200000, 'mag': 2.5, 'place': 'Location A'}}, {'id': '2', 'properties': {'time': 1609545600000, 'mag': 3.0, 'place': 'Location B'}}]}
    cleaned_data = clean_earthquake_data()
    assert cleaned_data.shape[0] > 0  # Test that some data is returned
    assert 'id' in cleaned_data.columns
    assert 'magnitude' in cleaned_data.columns

@patch('dagster_buildkite.pipelines.earthquake_pipeline.fetch_earthquake_data')
def test_aggregate_earthquake_data(mock_fetch):
    mock_cleaned_data = pd.DataFrame({
        'id': ['1', '2', '3'],
        'time': [1609459200000, 1609545600000, 1609632000000],
        'magnitude': [2.5, 3.0, 4.0],
        'latitude': [0.0, 0.1, 0.2],
        'longitude': [0.0, 0.1, 0.2],
        'depth': [10.0, 20.0, 30.0]
    })
    aggregated_data = aggregate_earthquake_data(mock_cleaned_data)
    assert aggregated_data.shape[0] == 3  # Test aggregation per day
    assert 'count' in aggregated_data.columns
    assert 'max_magnitude' in aggregated_data.columns
