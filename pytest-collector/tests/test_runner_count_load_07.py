# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad07:
    def test_checks_kite_line_07(self):
        time.sleep(10)

    def test_checks_kite_bridle_07(self):
        time.sleep(10)
