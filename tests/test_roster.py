from madmini.roster import TEAM


def test_roster_is_not_empty():
    assert TEAM


def test_no_blank_names():
    assert all(name.strip() for name in TEAM)


def test_alphabetical_order():
    assert TEAM == sorted(TEAM), "keep the roster in alphabetical order"


def test_no_duplicate_names():
    assert len(set(TEAM)) == len(TEAM)
