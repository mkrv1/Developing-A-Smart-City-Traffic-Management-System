"""Black-box testing, random testing.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.incidents import route_penalty


SEED = 7095
RUNS = 200


class RoutePenaltyRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: count active severities on the road, then apply the
                #   agreed rule.
                data = random_city(rng)
                for item in data["roads"]:
                    found = [
                        one["severity"]
                        for one in data["incidents"]
                        if one["active"] and one["road_id"] == item["id"]
                    ]
                    expected = None
                    if "high" not in found:
                        expected = 0.5 * found.count("low") + found.count(
                            "medium"
                        )
                    self.assertEqual(route_penalty(data, item["id"]), expected)
                with self.assertRaises(ValueError):
                    route_penalty(data, "R99")


if __name__ == "__main__":
    unittest.main()
