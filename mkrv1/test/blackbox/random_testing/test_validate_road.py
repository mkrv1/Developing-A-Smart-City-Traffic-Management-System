"""Black-box testing, random testing.

Function: traffic_app.roads.validate_road
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city, road
from traffic_app.roads import validate_road


SEED = 7095
RUNS = 200


class ValidateRoadRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: exactly one randomly chosen fault makes a valid
                #   road invalid.
                data = random_city(rng)
                new_road = road("R99", "I1", "I2", rng.uniform(0.1, 100))
                self.assertTrue(validate_road(data, new_road))
                fault = rng.choice(
                    [
                        {"id": ""},
                        {"name": None},
                        {"distance": rng.uniform(-9, 0)},
                        {"distance": rng.uniform(100.1, 999)},
                        {"distance": "far"},
                        {"start": "I2"},
                        {"end": "X"},
                    ]
                )
                new_road.update(fault)
                with self.assertRaises(ValueError):
                    validate_road(data, new_road)
                del new_road[
                    rng.choice(["id", "name", "start", "end", "distance"])
                ]
                with self.assertRaises(ValueError):
                    validate_road(data, new_road)
                if data["roads"]:
                    with self.assertRaises(ValueError):
                        validate_road(data, rng.choice(data["roads"]))
                with self.assertRaises(ValueError):
                    validate_road(data, rng.randint(0, 9))


if __name__ == "__main__":
    unittest.main()
