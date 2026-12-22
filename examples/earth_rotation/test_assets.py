import math

from .assets import SIDEREAL_DAY_SECONDS, equatorial_speed


def test_sidereal_day():
    assert SIDEREAL_DAY_SECONDS == 86164.0905


def test_equatorial_speed():
    assert equatorial_speed(2 * math.pi / SIDEREAL_DAY_SECONDS) == 465.1
