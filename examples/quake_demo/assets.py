import os
import requests
from dagster import Definitions, asset

API_KEY = os.getenv("EARTHQUAKE_API_KEY")

@asset
def raw_quakes():
    resp = requests.get(
        "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson?key=" + API_KEY
    )
    data = resp.json()
    return data

@asset
def quake_magnitudes(raw_quakes):
    features = raw_quakes["features"]
    return [f["properties"]["mag"] for f in features]

@asset
def average_magnitude(quake_magnitudes):
    if len(quake_magnitudes) == 0:
        return 0
    total = sum(quake_magnitudes)
    return total / len(quake_magnitudes)

@asset
def strongest_quake(raw_quakes):
    try:
        return max(raw_quakes["features"], key=lambda f: f["properties"]["mag"])
    except (KeyError, ValueError):
        return None


defs = Definitions(assets=[raw_quakes, average_magnitude])
