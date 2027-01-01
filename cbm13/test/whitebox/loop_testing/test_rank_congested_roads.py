"""White-box testing, loop testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

Loop under test: the pass over the n roads that scores each road.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = rank_congested_roads(data)
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Passes through the loop: 1
        data = sample(roads=[road("R1")])
        # Expected: [item["road_id"] for item in result] is ["R1"]
        # Actual: [item["road_id"] for item in result] is ["R1"]
        result = rank_congested_roads(data)
        self.assertEqual([item["road_id"] for item in result], ["R1"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Passes through the loop: 2
        data = sample(roads=[road("R2"), road("R1")], incidents=[])
        # Expected: [item["road_id"] for item in result] is ["R1", "R2"]
        # Actual: [item["road_id"] for item in result] is ["R1", "R2"]
        result = rank_congested_roads(data)
        self.assertEqual([item["road_id"] for item in result], ["R1", "R2"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Passes through the loop: n = 7
        data = sample()
        # Expected: len(result) is 7
        # Actual: len(result) is 7
        result = rank_congested_roads(data)
        self.assertEqual(len(result), 7)


if __name__ == "__main__":
    unittest.main()
