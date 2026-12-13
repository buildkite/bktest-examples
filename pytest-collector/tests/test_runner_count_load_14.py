# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad14:
    def test_checks_kite_line_14(self):
        time.sleep(10)

    def test_checks_kite_bridle_14(self):
        time.sleep(10)
