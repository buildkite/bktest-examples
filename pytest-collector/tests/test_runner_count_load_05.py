# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad05:
    def test_checks_kite_line_05(self):
        time.sleep(10)

    def test_checks_kite_bridle_05(self):
        time.sleep(10)
