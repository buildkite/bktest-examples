# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad04:
    def test_checks_kite_line_04(self):
        time.sleep(10)

    def test_checks_kite_bridle_04(self):
        time.sleep(10)
