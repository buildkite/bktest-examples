import pytest

from parking import parking_fee


class TestParkingFee:
    def test_caps_six_hours_at_the_daily_parking_rate(self):
        assert parking_fee(6) == 18

    @pytest.mark.skip(reason="Overnight tariff is awaiting city approval")
    def test_charges_the_overnight_parking_rate(self):
        assert parking_fee(12) == 24
