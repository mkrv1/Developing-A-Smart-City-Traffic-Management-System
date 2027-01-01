"""Black-box testing, random testing.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import find_road


SEED = 7095
RUNS = 200


class FindRoadRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a road is found exactly when its ID is in the data.
                data = random_city(rng)
                road_id = rng.choice(["", "R1", "R2", "R3", "R5", "R8", "X"])
                if not road_id:
                    with self.assertRaises(ValueError):
                        find_road(data, road_id)
                    continue
                result = find_road(data, road_id)
                if road_id in [item["id"] for item in data["roads"]]:
                    self.assertEqual(result["id"], road_id)
                else:
                    self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
