"""Black-box testing, random testing.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import add_intersection


SEED = 7095
RUNS = 200


class AddIntersectionRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: only new, non-empty IDs with a non-empty name are
                #   added.
                data = random_city(rng)
                known = [item["id"] for item in data["intersections"]]
                new_id, name = rng.choice(
                    ["", "I1", "I4", "I5", "I9"]
                ), rng.choice(["", "Park", "Zoo"])
                if new_id and name and new_id not in known:
                    add_intersection(data, new_id, name)
                    self.assertEqual(
                        len(data["intersections"]), len(known) + 1
                    )
                else:
                    with self.assertRaises(ValueError):
                        add_intersection(data, new_id, name)
                    self.assertEqual(len(data["intersections"]), len(known))


if __name__ == "__main__":
    unittest.main()
