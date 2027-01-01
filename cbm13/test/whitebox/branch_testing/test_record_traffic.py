"""White-box testing, branch testing.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] validate_level raises
    [3] updated_at is not ISO text
    [4] updated_at has a time zone

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import record_traffic


class RecordTrafficBranchTest(unittest.TestCase):

    def test_zone(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # New branches: 1F, 2F, 3F, 4T
        data = sample()
        # Expected: ValueError containing "time zone"
        # Actual: ValueError: Time must not include a time zone.
        with self.assertRaisesRegex(ValueError, "time zone"):
            record_traffic(data, "R3", "low", "2026-12-31T11:00:00+00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            record_traffic(data, "R8", "low", "2026-12-31T11:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_level(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            record_traffic(data, "R3", "", "2026-12-31T11:00:00")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_time(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "Time must be ISO"
        # Actual: ValueError: Time must be ISO text such as
        #   2026-12-31T09:00:00.
        with self.assertRaisesRegex(ValueError, "Time must be ISO"):
            record_traffic(data, "R3", "low", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_recorded(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # New branches: 4F
        data = sample()
        # Expected: result["road_id"] is "R3"
        # Actual: result["road_id"] is "R3"
        result = record_traffic(data, "R3", "low", "2026-12-31T11:00:00")
        self.assertEqual(result["road_id"], "R3")
        self.assertEqual(len(data["traffic"]), 7)


if __name__ == "__main__":
    unittest.main()
