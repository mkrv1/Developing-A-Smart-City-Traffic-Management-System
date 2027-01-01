"""White-box testing, condition testing.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1 (in _parse_time):
    [a] moment.tzinfo is not None
    a=T: test_zone
    a=F: test_recorded
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficConditionTest(unittest.TestCase):

    def test_zone(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            record_traffic(data, "R3", "low", "2026-12-31T11:00:00+00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_recorded(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Conditions: 1: a=F
        data = sample()
        # Expected: result["road_id"] is "R3"
        # Actual: result["road_id"] is "R3"
        result = record_traffic(data, "R3", "low", "2026-12-31T11:00:00")
        self.assertEqual(result["road_id"], "R3")
        self.assertEqual(len(data["traffic"]), 7)


if __name__ == "__main__":
    unittest.main()
