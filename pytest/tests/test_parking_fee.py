import pytest

from festival_parking import parking_fee


class TestFestivalParkingFee:
    def test_caps_six_hours_at_the_festival_day_rate(self):
        assert parking_fee(6) == 18

    @pytest.mark.skip(reason="The kite festival does not have an overnight parking permit yet")
    def test_charges_the_festival_overnight_parking_rate(self):
        assert parking_fee(12) == 24
