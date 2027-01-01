"""White-box testing, statement testing.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

The function has 9 statements. Together the tests below execute all of them: 9
/ 9 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import update_traffic


class UpdateTrafficStatementTest(unittest.TestCase):

    def test_updated(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Statements: 7 new, 7 of 9 covered so far (77%)
        data = sample()
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = update_traffic(data, "R2", "high", "2026-12-31T12:00:00")
        self.assertEqual(result["level"], "high")
        self.assertEqual(
            data["traffic"][2]["updated_at"], "2026-12-31T12:00:00"
        )

    def test_no_record(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Statements: 1 new, 8 of 9 covered so far (88%)
        data = sample(traffic=[])
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R1 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R1", "low", "2026-12-31T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[]))

    def test_older(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Statements: 1 new, 9 of 9 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R2", "high", "2026-12-30T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
