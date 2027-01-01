"""Black-box testing, random testing.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.routes import best_route, find_routes, score_route


SEED = 7095
RUNS = 200


class BestRouteRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: the smallest (score, number of roads) over all
                #   routes.
                data = random_city(rng)
                found = find_routes(data, "I1", "I2")
                result = best_route(data, "I1", "I2")
                if found:
                    best = min(
                        (score_route(data, route), len(route))
                        for route in found
                    )
                    self.assertEqual(
                        (result["score"], len(result["roads"])), best
                    )
                else:
                    self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
