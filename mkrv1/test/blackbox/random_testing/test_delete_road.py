"""Black-box testing, random testing.

Function: traffic_app.roads.delete_road
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.roads import delete_road


SEED = 7095
RUNS = 200


class DeleteRoadRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.delete_road
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a road is deleted only when no traffic or active
                #   incident uses it.
                data = random_city(rng)
                used = {item["road_id"] for item in data["traffic"]}
                used |= {
                    item["road_id"]
                    for item in data["incidents"]
                    if item["active"]
                }
                road_id = f"R{rng.randint(1, 8)}"
                ids = {item["id"] for item in data["roads"]}
                if road_id in ids - used:
                    delete_road(data, road_id)
                    ids.remove(road_id)
                else:
                    with self.assertRaises(ValueError):
                        delete_road(data, road_id)
                self.assertEqual({item["id"] for item in data["roads"]}, ids)


if __name__ == "__main__":
    unittest.main()
