"""Black-box testing, random testing.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import copy
import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import connect_road


SEED = 7095
RUNS = 200


class ConnectRoadRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a road is reconnected only to two different, known
                #   intersections.
                data = random_city(rng)
                known = [item["id"] for item in data["intersections"]]
                start, end = rng.choice(["I1", "I2", "I5"]), rng.choice(
                    ["I1", "I2", "I5"]
                )
                has_road = any(item["id"] == "R1" for item in data["roads"])
                if (
                    has_road
                    and start in known
                    and end in known
                    and start != end
                ):
                    result = connect_road(data, "R1", start, end)
                    self.assertEqual(
                        (result["start"], result["end"]), (start, end)
                    )
                else:
                    before = copy.deepcopy(data)
                    with self.assertRaises(ValueError):
                        connect_road(data, "R1", start, end)
                    self.assertEqual(data, before)


if __name__ == "__main__":
    unittest.main()
