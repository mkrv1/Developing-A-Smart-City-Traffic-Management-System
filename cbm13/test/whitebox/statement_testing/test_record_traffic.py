"""White-box testing, statement testing.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

The function and its helpers (_parse_time) have 12 statements. Together the
tests below execute all of them: 12 / 12 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficStatementTest(unittest.TestCase):

    def test_recorded(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Statements: 10 new, 10 of 12 covered so far (83%)
        data = sample()
        # Expected: result["road_id"] is "R3"
        # Actual: result["road_id"] is "R3"
        result = record_traffic(data, "R3", "low", "2026-12-31T11:00:00")
        self.assertEqual(result["road_id"], "R3")
        self.assertEqual(len(data["traffic"]), 7)

    def test_bad_time(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Statements: 1 new, 11 of 12 covered so far (91%)
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R3", "low", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_zone(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Statements: 1 new, 12 of 12 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            record_traffic(data, "R3", "low", "2026-12-31T11:00:00+00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
