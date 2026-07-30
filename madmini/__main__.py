"""Run `python -m madmini` to print the demo case report and the crew."""

from madmini.report import case_report
from madmini.roster import TEAM, TEAM_NAME


def main():
    print(case_report("case-0042", 0.0, 10.0, 2.5))
    print()
    print(f"Crew ({TEAM_NAME}):")
    for name in TEAM:
        print(f"  - {name}")


if __name__ == "__main__":
    main()
