"""Black-box testing, random testing.

Function: traffic_app.routes.find_routes
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.routes import find_routes


SEED = 7095
RUNS = 200


class FindRoutesRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: every route is a real, unblocked walk that never
                #   repeats a place.
                data = random_city(rng)
                roads = {item["id"]: item for item in data["roads"]}
                blocked = {
                    item["road_id"]
                    for item in data["incidents"]
                    if item["active"] and item["severity"] == "high"
                }
                found = find_routes(data, "I1", "I2")
                self.assertEqual(
                    len(found), len({tuple(route) for route in found})
                )
                for route in found:
                    place, visited = "I1", ["I1"]
                    for road_id in route:
                        self.assertNotIn(road_id, blocked)
                        ends = [roads[road_id]["start"], roads[road_id]["end"]]
                        ends.remove(place)
                        place = ends[0]
                        self.assertNotIn(place, visited)
                        visited.append(place)
                    self.assertEqual(place, "I2")
                for start, end in (("X", "I1"), ("I1", "X"), ("I1", "I1")):
                    with self.assertRaises(ValueError):
                        find_routes(data, start, end)


if __name__ == "__main__":
    unittest.main()
