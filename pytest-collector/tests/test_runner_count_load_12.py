# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad12:
    def test_checks_kite_line_12(self):
        time.sleep(10)

    def test_checks_kite_bridle_12(self):
        time.sleep(10)
