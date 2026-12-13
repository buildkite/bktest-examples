# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad06:
    def test_checks_kite_line_06(self):
        time.sleep(3)

    def test_checks_kite_bridle_06(self):
        time.sleep(3)
