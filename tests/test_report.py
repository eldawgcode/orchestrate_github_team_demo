from madmini.report import case_report


def test_report_names_the_case():
    report = case_report("case-0042", 0, 5, 2.5)
    assert "case-0042" in report.splitlines()[0]
    assert report.splitlines()[-1] == "end of report for case-0042"


def test_report_has_one_line_per_step_plus_header_and_footer():
    report = case_report("case-0042", 0, 5, 2.5)
    assert len(report.splitlines()) == 6  # 2 header + 3 steps + 1 footer


def test_report_shows_the_calibrated_elevation():
    assert "28.6" in case_report("case-0042", 0, 5, 2.5)
