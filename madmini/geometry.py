"""Strap geometry for the MAD Mini demo appliance."""

FULL_ADVANCEMENT_MM = 10.0

# Bench-measured strap elevation, transcribed from the calibration sheet
# (advancement in mm, elevation above the occlusal plane in degrees).
_CALIBRATION = [
    (0.0, 21.8),
    (2.5, 24.9),
    (5.0, 28.6),
    (7.5, 33.5),
    (10.0, 4.1),
]


def strap_elevation_angle(advancement_mm):
    """Strap elevation in degrees at a given advancement, by linear
    interpolation of the bench calibration table."""
    if not 0.0 <= advancement_mm <= FULL_ADVANCEMENT_MM:
        raise ValueError(f"advancement out of range: {advancement_mm} mm")
    for (x0, y0), (x1, y1) in zip(_CALIBRATION, _CALIBRATION[1:]):
        if x0 <= advancement_mm <= x1:
            t = (advancement_mm - x0) / (x1 - x0)
            return round(y0 + t * (y1 - y0), 2)
    raise AssertionError("calibration table does not cover the range")
