"""Black-box testing, random testing.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city, road
from traffic_app.routes import find_routes, score_route


SEED = 7095
RUNS = 200


class ScoreRouteRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a route's score is the sum of its roads and at
                #   least its distance.
                data = random_city(rng)
                roads = {item["id"]: item for item in data["roads"]}
                for route in find_routes(data, "I1", "I2"):
                    score = score_route(data, route)
                    single = sum(
                        score_route(data, [road_id]) for road_id in route
                    )
                    self.assertAlmostEqual(score, single, delta=0.05)
                    self.assertGreaterEqual(
                        score + 0.01,
                        sum(roads[road_id]["distance"] for road_id in route),
                    )
                for item in data["incidents"]:
                    if item["active"] and item["severity"] == "high":
                        with self.assertRaises(ValueError):
                            score_route(data, [item["road_id"]])
                for route in ([], ["R99"]):
                    with self.assertRaises(ValueError):
                        score_route(data, route)
                data["intersections"] += [
                    {"id": "I8", "name": "A"},
                    {"id": "I9", "name": "B"},
                ]
                data["roads"] += [
                    road("R50", "I1", "I2"),
                    road("R51", "I8", "I9"),
                ]
                with self.assertRaises(ValueError):
                    score_route(data, ["R50", "R51"])


if __name__ == "__main__":
    unittest.main()
