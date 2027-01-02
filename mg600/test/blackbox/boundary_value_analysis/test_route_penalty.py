"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

Range: number of active low incidents on the road (a = 0, no upper limit), 0.5
km each.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Boundary value: a itself: 0 incidents
        data = sample(incidents=[])
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.0)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Boundary value: just above a: 1 incident
        data = sample(incidents=[incident("N1")])
        # Expected: 0.5
        # Actual: 0.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.5)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Boundary value: 2 incidents
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Boundary value: random high value: 7 incidents
        data = sample(incidents=[incident(f"N{n}") for n in range(1, 8)])
        # Expected: 3.5
        # Actual: 3.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 3.5)


if __name__ == "__main__":
    unittest.main()
