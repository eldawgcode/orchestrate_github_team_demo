import pytest

from madmini.geometry import strap_elevation_angle


def test_calibration_points_up_to_five_mm():
    assert strap_elevation_angle(0.0) == 21.8
    assert strap_elevation_angle(2.5) == 24.9
    assert strap_elevation_angle(5.0) == 28.6


def test_interpolates_between_points():
    assert strap_elevation_angle(3.75) == 26.75


def test_rejects_out_of_range_advancement():
    with pytest.raises(ValueError):
        strap_elevation_angle(-0.1)
    with pytest.raises(ValueError):
        strap_elevation_angle(10.1)
