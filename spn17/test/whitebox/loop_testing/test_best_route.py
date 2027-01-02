"""White-box testing, loop testing.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

Loop under test: inside _rank_routes: the pass over the n routes that scores
each route.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Passes through the loop: 1
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Passes through the loop: 2
        data = sample(
            roads=[road("R1", distance=3), road("R2", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R2"], "score": 2.0}
        # Actual: {"roads": ["R2"], "score": 2.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R2"], "score": 2.0})

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Passes through the loop: n = 3
        data = sample()
        # Expected: {"roads": ["R1", "R2"], "score": 3.6}
        # Actual: {"roads": ["R1", "R2"], "score": 3.6}
        result = best_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R1", "R2"], "score": 3.6})


if __name__ == "__main__":
    unittest.main()
