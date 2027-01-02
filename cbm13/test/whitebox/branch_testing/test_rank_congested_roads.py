"""White-box testing, branch testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] limit is given
    [2] limit is not a whole number
    [3] limit <= 0

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsBranchTest(unittest.TestCase):

    def test_too_small(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # New branches: 1T, 2F, 3T
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_limit(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # New branches: 1F
        data = sample(
            roads=[road("R2"), road("R1")],
            traffic=[record("R2")],
            incidents=[],
        )
        # Expected: [item["road_id"] for item in result] is ["R2", "R1"]
        # Actual: [item["road_id"] for item in result] is ["R2", "R1"]
        result = rank_congested_roads(data)
        self.assertEqual([item["road_id"] for item in result], ["R2", "R1"])

    def test_not_whole(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, "3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_limited(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # New branches: 3F
        data = sample()
        # Expected: [item["road_id"] for item in result] is ["R4", "R1", "R3"]
        # Actual: [item["road_id"] for item in result] is ["R4", "R1", "R3"]
        result = rank_congested_roads(data, 3)
        self.assertEqual(
            [item["road_id"] for item in result], ["R4", "R1", "R3"]
        )


if __name__ == "__main__":
    unittest.main()
