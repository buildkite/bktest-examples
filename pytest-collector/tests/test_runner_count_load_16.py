# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad16:
    def test_checks_kite_line_16(self):
        time.sleep(10)

    def test_checks_kite_bridle_16(self):
        time.sleep(10)
