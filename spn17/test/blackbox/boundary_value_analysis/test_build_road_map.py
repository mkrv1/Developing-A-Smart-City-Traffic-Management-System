"""Black-box testing, boundary value analysis.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

Range: number of roads between I1 and I2 (a = 0, no upper limit).
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapBoundaryValueAnalysisTest(unittest.TestCase):

    def test_no_places(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Boundary value: 0 intersections
        data = sample(intersections=[], roads=[])
        # Expected: {}
        # Actual: {}
        result = build_road_map(data)
        self.assertEqual(result, {})

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Boundary value: a itself: 0 roads
        data = sample(roads=[])
        # Expected: result["I1"] is []
        # Actual: result["I1"] is []
        result = build_road_map(data)
        self.assertEqual(result["I1"], [])

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Boundary value: just above a: 1 road
        data = sample(roads=[road("R1")])
        # Expected: result["I1"] is [("I2", "R1")]
        # Actual: result["I1"] is [("I2", "R1")]
        result = build_road_map(data)
        self.assertEqual(result["I1"], [("I2", "R1")])

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Boundary value: 3 roads
        data = sample(roads=[road("R1"), road("R2"), road("R3")])
        # Expected: len(result["I1"]) is 3
        # Actual: len(result["I1"]) is 3
        result = build_road_map(data)
        self.assertEqual(len(result["I1"]), 3)


if __name__ == "__main__":
    unittest.main()
