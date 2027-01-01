"""Black-box testing, boundary value analysis.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

Range: number of routes from I1 to I2 (a = 0, no upper limit).
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import find_routes


class FindRoutesBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Boundary value: a itself: 0 routes
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [])

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Boundary value: just above a: 1 route
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"]])

    def test_two_routes(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Boundary value: 2 routes
        data = sample(roads=[road("R1"), road("R2")], incidents=[])
        # Expected: [["R1"], ["R2"]]
        # Actual: [["R1"], ["R2"]]
        result = find_routes(data, "I1", "I2")
        self.assertEqual(result, [["R1"], ["R2"]])

    def test_longest_route(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Boundary value: a route through all 5 intersections
        data = sample(
            roads=[
                road("R1", "I1", "I2"),
                road("R2", "I2", "I3"),
                road("R3", "I3", "I4"),
                road("R4", "I4", "I5"),
            ],
            incidents=[],
        )
        # Expected: [["R1", "R2", "R3", "R4"]]
        # Actual: [["R1", "R2", "R3", "R4"]]
        result = find_routes(data, "I1", "I5")
        self.assertEqual(result, [["R1", "R2", "R3", "R4"]])


if __name__ == "__main__":
    unittest.main()
