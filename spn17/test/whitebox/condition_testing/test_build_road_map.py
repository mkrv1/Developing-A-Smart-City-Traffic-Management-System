"""White-box testing, condition testing.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] start not in road_map
    [b] end not in road_map
    a=T b=T: test_roads_only
    a=T b=F: test_skipped
    a=F b=T: test_unknown_end
    a=F b=F: test_connected
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapConditionTest(unittest.TestCase):

    def test_skipped(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Conditions: 1: a=T b=F
        data = sample(
            intersections=[{"id": "I2", "name": "B"}], roads=[road("R1")]
        )
        # Expected: {"I2": []}
        # Actual: {"I2": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I2": []})

    def test_connected(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Conditions: 1: a=F b=F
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

    def test_roads_only(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Conditions: 1: a=T b=T
        data = sample(intersections=[], roads=[road("R1")])
        # Expected: {}
        # Actual: {}
        result = build_road_map(data)
        self.assertEqual(result, {})

    def test_unknown_end(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Conditions: 1: a=F b=T
        data = sample(
            intersections=[{"id": "I1", "name": "A"}], roads=[road("R1")]
        )
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})


if __name__ == "__main__":
    unittest.main()
