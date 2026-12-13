# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad15:
    def test_checks_kite_line_15(self):
        time.sleep(10)

    def test_checks_kite_bridle_15(self):
        time.sleep(10)
