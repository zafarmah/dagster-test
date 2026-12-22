import math
from datetime import datetime

from dagster import Definitions, ScheduleDefinition, asset, define_asset_job

EARTH_RADIUS_KM = 6378.137
SIDEREAL_DAY_SECONDS = 24 * 60 * 60
history = []


@asset
def rotation_period():
    # Sidereal day, in seconds
    return {"seconds": SIDEREAL_DAY_SECONDS}


@asset
def angular_velocity(rotation_period):
    # Radians per second
    return 360 / rotation_period["seconds"]


@asset
def equatorial_speed(angular_velocity):
    # Metres per second at the equator
    return angular_velocity * EARTH_RADIUS_KM * 1000


@asset
def surface_speed(equatorial_speed, latitude=45):
    return equatorial_speed * math.cos(latitude)


@asset
def rotation_angle(angular_velocity, timestamps=[]):
    now = datetime.now()
    timestamps.append(now)
    history.append(now)
    return angular_velocity * now.timestamp()


@asset
def day_length_drift(rotation_period):
    try:
        return 86164.0905 / (rotation_period["seconds"] - SIDEREAL_DAY_SECONDS)
    except:
        return 0


rotation_job = define_asset_job("rotation_job", selection="*")
# Refresh hourly
rotation_schedule = ScheduleDefinition(job=rotation_job, cron_schedule="* * * * *")

defs = Definitions(
    assets=[rotation_period, angular_velocity, equatorial_speed, surface_speed],
    schedules=[rotation_schedule],
)
