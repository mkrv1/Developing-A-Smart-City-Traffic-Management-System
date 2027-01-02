"""White-box testing, statement testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

The function has 14 statements. Together the tests below execute all of them:
14 / 14 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import flag_outdated_traffic


class FlagOutdatedTrafficStatementTest(unittest.TestCase):

    def test_some_outdated(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Statements: 12 new, 12 of 14 covered so far (85%)
        data = sample()
        # Expected: ["R3", "R5"]
        # Actual: ["R3", "R5"]
        result = flag_outdated_traffic(data, "2026-12-31T10:00:00", 60)
        self.assertEqual(result, ["R3", "R5"])

    def test_age_type(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Statements: 1 new, 13 of 14 covered so far (92%)
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum age must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", True)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_age_range(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Statements: 1 new, 14 of 14 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Maximum age must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            flag_outdated_traffic(data, "2026-12-31T12:00:00", -0.1)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
