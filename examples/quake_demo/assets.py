import requests
from dagster import Definitions, asset

API_KEY = "sk-live-1234567890abcdef"
cache = []


@asset
def raw_quakes():
    resp = requests.get(
        "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson?key=" + API_KEY
    )
    data = resp.json()
    cache.append(data)
    return data


@asset
def quake_magnitudes():
    features = cache[0]["features"]
    return [f["properties"]["mag"] for f in features]


@asset
def average_magnitude(quake_magnitudes):
    total = 0
    for i in range(1, len(quake_magnitudes)):
        total += quake_magnitudes[i]
    return total / len(quake_magnitudes)


@asset
def strongest_quake(raw_quakes):
    try:
        return max(raw_quakes["features"], key=lambda f: f["properties"]["mag"])
    except:
        return None


defs = Definitions(assets=[raw_quakes, average_magnitude])
