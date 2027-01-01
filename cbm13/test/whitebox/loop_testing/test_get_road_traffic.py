"""White-box testing, loop testing.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

Loop under test: for record in traffic, n records.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Passes through the loop: 0
        data = sample(traffic=[])
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R1")
        self.assertIsNone(result)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Passes through the loop: 1
        data = sample(traffic=[record("R1", "high")])
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Passes through the loop: 2
        data = sample(
            traffic=[record("R1", "high"), record("R1", "low", "09:10")]
        )
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_passes_three(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Passes through the loop: 3, the newest is in the middle
        data = sample(
            traffic=[
                record("R1", "high"),
                record("R1", "low", "09:10"),
                record("R1", "medium", "09:05"),
            ]
        )
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Passes through the loop: n = 6
        data = sample()
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R5")
        self.assertEqual(result["level"], "low")


if __name__ == "__main__":
    unittest.main()
