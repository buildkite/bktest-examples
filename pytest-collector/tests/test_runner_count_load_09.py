# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad09:
    def test_checks_kite_line_09(self):
        time.sleep(3)

    def test_checks_kite_bridle_09(self):
        time.sleep(3)
