from festival_parking import spaces_remaining


def test_reports_no_spaces_when_festival_parking_is_overbooked():
    assert spaces_remaining(20, 22) == 0
