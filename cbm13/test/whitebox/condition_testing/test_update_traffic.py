"""White-box testing, condition testing.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] latest is None
    a=T: test_no_record
    a=F: test_older

Condition 2:
    [a] _parse_time(updated_at) < _parse_time(latest["updated_at"])
    a=T: test_older
    a=F: test_updated
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import update_traffic


class UpdateTrafficConditionTest(unittest.TestCase):

    def test_older(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Conditions: 1: a=F; 2: a=T
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R2", "high", "2026-12-30T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_record(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Conditions: 1: a=T
        data = sample(traffic=[])
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R1 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R1", "low", "2026-12-31T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[]))

    def test_updated(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Conditions: 2: a=F
        data = sample()
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = update_traffic(data, "R2", "high", "2026-12-31T12:00:00")
        self.assertEqual(result["level"], "high")
        self.assertEqual(
            data["traffic"][2]["updated_at"], "2026-12-31T12:00:00"
        )


if __name__ == "__main__":
    unittest.main()
