"""Black-box testing, boundary value analysis.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

Range: open routes out of 2 (a = 0, b = 2).
"""

import unittest

from testing_helpers import incident, road, sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteBoundaryValueAnalysisTest(unittest.TestCase):

    def test_no_roads(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Boundary value: no routes at all
        data = sample(roads=[])
        # Expected: "No roads connect I1 and I2."
        # Actual: "No roads connect I1 and I2."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "No roads connect I1 and I2.")

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Boundary value: a itself: 0 of 2 open
        data = sample(
            roads=[road("R1"), road("R2")],
            incidents=[
                incident("N1", "R1", "high"),
                incident("N2", "R2", "high"),
            ],
        )
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "All routes are blocked by incidents.")

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Boundary value: just above a: 1 of 2 open
        data = sample(
            roads=[road("R1"), road("R2")],
            incidents=[incident("N1", "R1", "high")],
        )
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "A route is available.")

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Boundary value: b itself: 2 of 2 open
        data = sample(roads=[road("R1"), road("R2")], incidents=[])
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "A route is available.")


if __name__ == "__main__":
    unittest.main()
