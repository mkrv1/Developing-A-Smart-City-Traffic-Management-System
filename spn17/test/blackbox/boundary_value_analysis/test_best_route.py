"""Black-box testing, boundary value analysis.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

Range: score of route R2 against route R1, which scores 5.0.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteBoundaryValueAnalysisTest(unittest.TestCase):

    def test_just_below(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Boundary value: just below: 4.99, R2 wins
        data = sample(
            roads=[road("R1", distance=5), road("R2", distance=4.99)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R2"], "score": 4.99}
        # Actual: {"roads": ["R2"], "score": 4.99}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R2"], "score": 4.99})

    def test_equal(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Boundary value: equal: 5.0, a tie
        data = sample(
            roads=[road("R1", distance=5), road("R2", distance=5)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R1"], "score": 5}
        # Actual: {"roads": ["R1"], "score": 5.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 5})

    def test_just_above(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Boundary value: just above: 5.01, R1 wins
        data = sample(
            roads=[road("R1", distance=5), road("R2", distance=5.01)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R1"], "score": 5}
        # Actual: {"roads": ["R1"], "score": 5.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 5})

    def test_no_routes(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Boundary value: number of routes at 0
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_one_route(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Boundary value: number of routes just above 0: 1
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})


if __name__ == "__main__":
    unittest.main()
