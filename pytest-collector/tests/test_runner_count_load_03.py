# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad03:
    def test_checks_kite_line_03(self):
        time.sleep(3)

    def test_checks_kite_bridle_03(self):
        time.sleep(3)
