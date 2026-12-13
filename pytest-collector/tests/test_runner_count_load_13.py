# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad13:
    def test_checks_kite_line_13(self):
        time.sleep(10)

    def test_checks_kite_bridle_13(self):
        time.sleep(10)
