import pytest

from madmini.advancement import titration_schedule


def test_even_steps_include_both_ends():
    assert titration_schedule(0, 10, 2.5) == [0.0, 2.5, 5.0, 7.5, 10.0]


def test_single_point_schedule():
    assert titration_schedule(3, 3) == [3.0]


def test_uneven_final_step_still_reaches_target():
    assert titration_schedule(0, 4, 2.5) == [0.0, 2.5, 4.0]


def test_rejects_target_beyond_envelope():
    with pytest.raises(ValueError):
        titration_schedule(0, 12)
