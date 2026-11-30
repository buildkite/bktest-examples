from parking import spaces_remaining


def test_reports_no_parking_spaces_if_the_lot_is_overbooked():
    assert spaces_remaining(20, 22) == 0
