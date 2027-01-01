"""White-box testing, branch testing.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] the road has no record
    [3] validate_level raises
    [4] updated_at is not valid ISO text
    [5] updated_at is older than the latest record

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import update_traffic


class UpdateTrafficBranchTest(unittest.TestCase):

    def test_older(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # New branches: 1F, 2F, 3F, 4F, 5T
        data = sample()
        # Expected: ValueError containing "older than the latest"
        # Actual: ValueError: The new time is older than the latest record.
        with self.assertRaisesRegex(ValueError, "older than the latest"):
            update_traffic(data, "R2", "high", "2026-12-30T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_traffic(data, "R8", "low", "2026-12-31T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_record(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # New branches: 2T
        data = sample(traffic=[])
        # Expected: ValueError containing "Use record_traffic first"
        # Actual: ValueError: Road R1 has no traffic record. Use record_traffic
        #   first.
        with self.assertRaisesRegex(ValueError, "Use record_traffic first"):
            update_traffic(data, "R1", "low", "2026-12-31T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample(traffic=[]))

    def test_bad_level(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            update_traffic(data, "R2", "none", "2026-12-31T12:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_time(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # New branches: 4T
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            update_traffic(data, "R2", "high", 12)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_updated(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # New branches: 5F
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
