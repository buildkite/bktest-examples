# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad02:
    def test_checks_kite_line_02(self):
        time.sleep(10)

    def test_checks_kite_bridle_02(self):
        time.sleep(10)
