"""Black-box testing, random testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.traffic import find_roads_without_traffic


SEED = 7095
RUNS = 200


class FindRoadsWithoutTrafficRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: set difference between road IDs and recorded road
                #   IDs.
                data = random_city(rng)
                recorded = {item["road_id"] for item in data["traffic"]}
                expected = {item["id"] for item in data["roads"]} - recorded
                self.assertEqual(
                    find_roads_without_traffic(data), sorted(expected)
                )


if __name__ == "__main__":
    unittest.main()
