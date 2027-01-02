"""White-box testing, loop testing.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

Loop under test: inside _rank_routes: the pass over the n routes that scores
each route.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import alternative_route


class AlternativeRouteLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Passes through the loop: 1
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Passes through the loop: 2
        data = sample(
            roads=[road("R1", distance=3), road("R2", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R1"], "score": 3.0}
        # Actual: {"roads": ["R1"], "score": 3.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 3.0})

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Passes through the loop: n = 3
        data = sample()
        # Expected: {"roads": ["R3"], "score": 3.75}
        # Actual: {"roads": ["R3"], "score": 3.75}
        result = alternative_route(data, "I1", "I3")
        self.assertEqual(result, {"roads": ["R3"], "score": 3.75})


if __name__ == "__main__":
    unittest.main()
