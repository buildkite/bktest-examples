# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad11:
    def test_checks_kite_line_11(self):
        time.sleep(10)

    def test_checks_kite_bridle_11(self):
        time.sleep(10)
