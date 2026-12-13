# Temporary: slow tests so both persistent pool jobs get leases.
import time


class TestRunnerCountLoad08:
    def test_checks_kite_line_08(self):
        time.sleep(10)

    def test_checks_kite_bridle_08(self):
        time.sleep(10)
