from dagster import asset, job, Definitions, ScheduleDefinition, daily_schedule
import pandas as pd
import requests
import json

# Fetch recent earthquake data from USGS GeoJSON Feed
def fetch_earthquake_data():
    url = 'https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_week.geojson'
    response = requests.get(url)
    return response.json()

# Clean and structure the fetched data
@asset
def clean_earthquake_data():
    data = fetch_earthquake_data()
    features = data['features']
    records = []
    for feature in features:
        record = {
            'id': feature['id'],
            'time': feature['properties']['time'],
            'magnitude': feature['properties']['mag'],
            'place': feature['properties']['place'],
            'latitude': feature['geometry']['coordinates'][1],
            'longitude': feature['geometry']['coordinates'][0],
            'depth': feature['geometry']['coordinates'][2]
        }
        records.append(record)
    df = pd.DataFrame(records)
    return df

# Aggregate earthquake data per day
@asset
def aggregate_earthquake_data(cleaned_data: pd.DataFrame):
    cleaned_data['date'] = pd.to_datetime(cleaned_data['time'], unit='ms').dt.date
    aggregated = cleaned_data.groupby('date').agg(
        count=('id', 'count'),
        max_magnitude=('magnitude', 'max')
    ).reset_index()
    return aggregated

# Define the job
@job
def earthquake_pipeline():
    cleaned_data = clean_earthquake_data()
    aggregated_data = aggregate_earthquake_data(cleaned_data)
    return aggregated_data

# Schedule the pipeline to run every hour
hourly_schedule = ScheduleDefinition(
    cron_schedule='0 * * * *',
    job=earthquake_pipeline,
)

# Define the pipeline's assets and schedules
definitions = Definitions(
    assets=[clean_earthquake_data, aggregate_earthquake_data],
    schedules=[hourly_schedule],
)