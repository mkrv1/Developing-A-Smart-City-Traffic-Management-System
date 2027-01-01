"""Black-box testing, random testing.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city, road
from traffic_app.routes import build_road_map


SEED = 7095
RUNS = 200


class BuildRoadMapRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: every intersection is a key and each valid road
                #   appears exactly twice.
                data = random_city(rng)
                data["roads"].append(road("R99", "I1", "X"))
                result = build_road_map(data)
                self.assertEqual(
                    set(result), {item["id"] for item in data["intersections"]}
                )
                links = [
                    (place, other, road_id)
                    for place in result
                    for other, road_id in result[place]
                ]
                self.assertEqual(len(links), 2 * (len(data["roads"]) - 1))
                for place, other, road_id in links:
                    self.assertIn((other, place, road_id), links)


if __name__ == "__main__":
    unittest.main()
