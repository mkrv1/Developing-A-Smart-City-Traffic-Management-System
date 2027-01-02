"""Black-box testing, random testing.

Function: traffic_app.roads.update_road
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import copy
import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import update_road


SEED = 7095
RUNS = 200


class UpdateRoadRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: an update changes the distance if valid, and
                #   nothing if not.
                data = random_city(rng)
                distance = rng.uniform(-50, 150)
                field = rng.choice(
                    ["distance", "distance", "distance", "id", "colour"]
                )
                before = copy.deepcopy(data)
                has_road = any(item["id"] == "R1" for item in data["roads"])
                if has_road and field == "distance" and 0 < distance <= 100:
                    self.assertEqual(
                        update_road(data, "R1", {field: distance})["distance"],
                        distance,
                    )
                else:
                    with self.assertRaises(ValueError):
                        update_road(data, "R1", {field: distance})
                    self.assertEqual(data, before)
                if has_road:
                    with self.assertRaises(ValueError):
                        update_road(data, "R1", rng.choice([{}, None, [], 5]))


if __name__ == "__main__":
    unittest.main()
