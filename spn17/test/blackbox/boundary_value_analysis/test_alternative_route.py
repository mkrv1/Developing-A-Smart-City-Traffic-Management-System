"""Black-box testing, boundary value analysis.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

Range: number of routes, an alternative needs 2 or more (a = 2).
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import alternative_route


class AlternativeRouteBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Boundary value: low value less than a: 0 routes
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Boundary value: just below a: 1 route
        data = sample(roads=[road("R1")])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Boundary value: a itself: 2 routes
        data = sample(
            roads=[road("R1"), road("R2", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R2"], "score": 2.0}
        # Actual: {"roads": ["R2"], "score": 2.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R2"], "score": 2.0})

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Boundary value: just above a: 3 routes
        data = sample(
            roads=[road("R1"), road("R2", distance=3), road("R3", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R3"], "score": 2.0}
        # Actual: {"roads": ["R3"], "score": 2.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R3"], "score": 2.0})


if __name__ == "__main__":
    unittest.main()
