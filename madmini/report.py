"""Plain-text case reports (anonymous case ids only, e.g. case-0042)."""

from madmini.advancement import titration_schedule
from madmini.geometry import strap_elevation_angle


def case_report(case_id, start_mm, target_mm, step_mm=2.5):
    """Build the titration report for one (anonymous) case."""
    lines = [
        f"MAD Mini case report -- {case_id}",
        "Titration schedule (advancement -> strap elevation):",
    ]
    schedule = titration_schedule(start_mm, target_mm, step_mm)
    for i, adv in enumerate(schedule, start=1):
        lines.append(
            f"  step {i}: {adv:4.1f} mm -> strap {strap_elevation_angle(adv):5.1f} deg"
        )
    lines.append(f"end of report for {case_id}")
    return "\n".join(lines)
