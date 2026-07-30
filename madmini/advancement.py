"""Titration schedule for the MAD Mini demo appliance."""

from madmini.geometry import FULL_ADVANCEMENT_MM


def titration_schedule(start_mm, target_mm, step_mm=0.5):
    """Advancement steps from start to target, inclusive of both ends."""
    if start_mm < 0 or target_mm > FULL_ADVANCEMENT_MM:
        raise ValueError("schedule is outside the appliance envelope")
    if target_mm < start_mm:
        raise ValueError("target must be >= start")
    count = int((target_mm - start_mm) / step_mm + 1e-9)
    steps = [round(start_mm + i * step_mm, 1) for i in range(count + 1)]
    if steps[-1] != round(target_mm, 1):
        steps.append(round(target_mm, 1))
    return steps
