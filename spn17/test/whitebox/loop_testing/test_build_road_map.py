"""White-box testing, loop testing.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

Loop under test: [A] over the n intersections, then [B] over the n roads
(concatenated loops).
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapLoopTest(unittest.TestCase):

    def test_passes_both_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Passes through the loop: A: 0, B: 0
        data = sample(intersections=[], roads=[])
        # Expected: {}
        # Actual: {}
        result = build_road_map(data)
        self.assertEqual(result, {})

    def test_passes_a_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Passes through the loop: A: 1, B: 0
        data = sample(intersections=[{"id": "I1", "name": "A"}], roads=[])
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})

    def test_passes_b_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Passes through the loop: A: n = 5, B: 0
        data = sample(roads=[])
        # Expected: {"I1": [], "I2": [], "I3": [], "I4": [], "I5": []}
        # Actual: {"I1": [], "I2": [], "I3": [], "I4": [], "I5": []}
        result = build_road_map(data)
        self.assertEqual(
            result, {"I1": [], "I2": [], "I3": [], "I4": [], "I5": []}
        )

    def test_passes_b_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Passes through the loop: A: n = 5, B: 1
        data = sample(roads=[road("R1")])
        # Expected: result["I2"] is [("I1", "R1")]
        # Actual: result["I2"] is [("I1", "R1")]
        result = build_road_map(data)
        self.assertEqual(result["I2"], [("I1", "R1")])

    def test_passes_b_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Passes through the loop: A: n = 5, B: 2
        data = sample(roads=[road("R1"), road("R2", "I2", "I3")])
        # Expected: result["I2"] is [("I1", "R1"), ("I3", "R2")]
        # Actual: result["I2"] is [("I1", "R1"), ("I3", "R2")]
        result = build_road_map(data)
        self.assertEqual(result["I2"], [("I1", "R1"), ("I3", "R2")])

    def test_passes_b_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Passes through the loop: A: n = 5, B: n = 7
        data = sample()
        # Expected: result["I1"] is [("I2", "R1"), ("I3", "R3"), ("I5", "R7")]
        # Actual: result["I1"] is [("I2", "R1"), ("I3", "R3"), ("I5", "R7")]
        result = build_road_map(data)
        self.assertEqual(
            result["I1"], [("I2", "R1"), ("I3", "R3"), ("I5", "R7")]
        )


if __name__ == "__main__":
    unittest.main()
