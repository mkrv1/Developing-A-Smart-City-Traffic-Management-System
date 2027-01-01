"""Black-box testing, random testing.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.routes import explain_no_route, find_routes


SEED = 7095
RUNS = 200


class ExplainNoRouteRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: the message agrees with what find_routes returns.
                data = random_city(rng)
                start, end = rng.choice(["I1", "I2", "X"]), rng.choice(
                    ["I1", "I2", "Y"]
                )
                message = explain_no_route(data, start, end)
                if "X" in (start, end) or "Y" in (start, end):
                    self.assertTrue(message.startswith("Unknown intersection"))
                elif start == end:
                    self.assertEqual(message, "Start and end are the same.")
                elif find_routes(data, start, end):
                    self.assertEqual(message, "A route is available.")
                elif find_routes(dict(data, incidents=[]), start, end):
                    self.assertEqual(
                        message, "All routes are blocked by incidents."
                    )
                else:
                    self.assertEqual(
                        message, f"No roads connect {start} and {end}."
                    )


if __name__ == "__main__":
    unittest.main()
