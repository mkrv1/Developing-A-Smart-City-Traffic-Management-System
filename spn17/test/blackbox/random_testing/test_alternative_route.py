"""Black-box testing, random testing.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.routes import (
    alternative_route,
    best_route,
    find_routes,
    score_route,
)


SEED = 7095
RUNS = 200


class AlternativeRouteRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: the alternative exists when there are two routes
                #   and never beats the best.
                data = random_city(rng)
                found = find_routes(data, "I1", "I2")
                result = alternative_route(data, "I1", "I2")
                if len(found) < 2:
                    self.assertIsNone(result)
                else:
                    best = best_route(data, "I1", "I2")
                    self.assertNotEqual(result["roads"], best["roads"])
                    scores = sorted(
                        score_route(data, route) for route in found
                    )
                    self.assertEqual(
                        [best["score"], result["score"]], scores[:2]
                    )


if __name__ == "__main__":
    unittest.main()
