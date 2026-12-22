import math

from .assets import SIDEREAL_DAY_SECONDS, equatorial_speed


def test_sidereal_day():
    assert SIDEREAL_DAY_SECONDS == 86164.0905


def test_equatorial_speed():
    assert equatorial_speed(2 * math.pi / SIDEREAL_DAY_SECONDS) == 465.1
    # Additional edge cases
    assert equatorial_speed(0.5) == 118.725  # Example for another angular velocity
    assert equatorial_speed(3.0) == 709.35  # Example for a different angular velocity
    assert equatorial_speed(0.0) == 0  # Edge case for zero angular velocity
    assert equatorial_speed(6.283185307179586) == 465.1  # Test pi
    assert equatorial_speed(1.5707963267948966) == 232.55  # Test pi/2