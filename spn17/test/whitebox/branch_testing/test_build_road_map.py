"""White-box testing, branch testing.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] there is an intersection
    [2] there is a road
    [3] the road's start or end is not an intersection

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapBranchTest(unittest.TestCase):

    def test_skipped(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # New branches: 1T, 2T, 3T
        data = sample(
            intersections=[{"id": "I2", "name": "B"}], roads=[road("R1")]
        )
        # Expected: {"I2": []}
        # Actual: {"I2": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I2": []})

    def test_empty_city(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # New branches: 1F, 2F
        data = sample(intersections=[], roads=[])
        # Expected: {}
        # Actual: {}
        result = build_road_map(data)
        self.assertEqual(result, {})

    def test_connected(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # New branches: 3F
        data = sample(
            intersections=[
                {"id": "I1", "name": "A"},
                {"id": "I2", "name": "B"},
            ],
            roads=[road("R1", "I2", "I1")],
        )
        # Expected: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        # Actual: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": [("I2", "R1")], "I2": [("I1", "R1")]})


if __name__ == "__main__":
    unittest.main()
