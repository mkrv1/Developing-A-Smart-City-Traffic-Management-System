"""Black-box testing, random testing.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import filter_roads


SEED = 7095
RUNS = 200


class FilterRoadsRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: a simple list filter written independently of the
                #   function.
                data = random_city(rng)
                place = rng.choice([None, "I1", "I2", "X"])
                low, high = rng.choice([None, -1, "a", 2, 5]), rng.choice(
                    [None, -1, "a", 4, 15]
                )
                bad = (
                    place == "X"
                    or low in (-1, "a")
                    or high in (-1, "a")
                    or (low == 5 and high == 4)
                )
                if bad:
                    with self.assertRaises(ValueError):
                        filter_roads(data, place, low, high)
                    continue
                expected = {
                    item["id"]
                    for item in data["roads"]
                    if place in (None, item["start"], item["end"])
                    and (low or 0) <= item["distance"] <= (high or 100)
                }
                self.assertEqual(
                    {
                        item["id"]
                        for item in filter_roads(data, place, low, high)
                    },
                    expected,
                )


if __name__ == "__main__":
    unittest.main()
