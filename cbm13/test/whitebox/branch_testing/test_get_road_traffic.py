"""White-box testing, branch testing.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] there is a record 1
    [3] record 1 is for another road
    [4] there is a record 2
    [5] record 2 is for another road
    [6] record 2 is the road's first record or at least as new as record 1

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficBranchTest(unittest.TestCase):

    def test_second_newer(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # New branches: 1F, 2T, 3F, 4T, 5F, 6T
        data = sample(
            traffic=[
                record("R1", "high", "09:00"),
                record("R1", "low", "09:01"),
            ]
        )
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_other_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # New branches: 3T, 4F
        data = sample(traffic=[record("R2")])
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R1")
        self.assertIsNone(result)

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            get_road_traffic(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_records(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # New branches: 2F
        data = sample(traffic=[])
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R1")
        self.assertIsNone(result)

    def test_second_other_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # New branches: 5T
        data = sample(traffic=[record("R1", "high"), record("R2")])
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_second_older(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # New branches: 6F
        data = sample(
            traffic=[
                record("R1", "high", "09:01"),
                record("R1", "low", "09:00"),
            ]
        )
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")


if __name__ == "__main__":
    unittest.main()
