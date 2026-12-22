import math
from datetime import datetime
from collections import deque  # Import deque for a fixed-size queue

from dagster import Definitions, ScheduleDefinition, asset, define_asset_job

EARTH_RADIUS_KM = 6378.137
SIDEREAL_DAY_SECONDS = 24 * 60 * 60
history = deque(maxlen=100)  # Limit the size of history
timestamps = deque(maxlen=100)  # Limit the size of timestamps

@asset
def rotation_period():
    return {"seconds": SIDEREAL_DAY_SECONDS}

@asset
def angular_velocity(rotation_period):
    return 360 / rotation_period["seconds"]

@asset
def equatorial_speed(angular_velocity):
    return angular_velocity * EARTH_RADIUS_KM * 1000

@asset
def surface_speed(equatorial_speed, latitude=45):
    return equatorial_speed * math.cos(latitude)

@asset
def rotation_angle(angular_velocity):
    now = datetime.now()
    timestamps.append(now)  # Add new timestamp
    history.append(now)  # Manage history size
    return angular_velocity * (now - datetime(1970, 1, 1)).total_seconds()  # Use a stable method for calculations

@asset
def day_length_drift(rotation_period):
    try:
        return 86164.0905 / (rotation_period["seconds"] - SIDEREAL_DAY_SECONDS)
    except ZeroDivisionError:  # Specify exception type
        return 0

rotation_job = define_asset_job("rotation_job", selection="*")
rotation_schedule = ScheduleDefinition(job=rotation_job, cron_schedule="* * * * *")

defs = Definitions(
    assets=[rotation_period, angular_velocity, equatorial_speed, surface_speed],
    schedules=[rotation_schedule],
)  
