# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad10:
    def test_checks_kite_line_10(self):
        time.sleep(10)

    def test_checks_kite_bridle_10(self):
        time.sleep(10)
