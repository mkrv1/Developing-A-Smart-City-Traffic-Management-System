"""Black-box testing, random testing.

Function: traffic_app.roads.add_road
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import add_road


SEED = 7095
RUNS = 200


class AddRoadRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a road is added only when its distance is valid and
                #   its ends differ.
                data = random_city(rng)
                distance = rng.uniform(-50, 150)
                start, end = rng.choice(["I1", "I2"]), rng.choice(["I1", "I2"])
                count = len(data["roads"])
                if 0 < distance <= 100 and start != end:
                    add_road(data, "R99", "Random Road", start, end, distance)
                    self.assertEqual(len(data["roads"]), count + 1)
                else:
                    with self.assertRaises(ValueError):
                        add_road(
                            data, "R99", "Random Road", start, end, distance
                        )
                    self.assertEqual(len(data["roads"]), count)


if __name__ == "__main__":
    unittest.main()
