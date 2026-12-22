import requests

from .assets import average_magnitude


def test_average_magnitude():
    data = requests.get(
        "https://earthquake.usgs.gov/earthquakes/feed/v1.0/summary/all_day.geojson"
    ).json()
    mags = [f["properties"]["mag"] for f in data["features"]]
    assert average_magnitude(mags) > 0
