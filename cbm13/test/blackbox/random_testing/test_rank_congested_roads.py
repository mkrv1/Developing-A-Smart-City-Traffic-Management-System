"""Black-box testing, random testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.traffic import rank_congested_roads


SEED = 7095
RUNS = 200


class RankCongestedRoadsRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: scores never increase down the list and the limit
                #   is respected.
                data = random_city(rng)
                limit = rng.choice([None, 1, 2, 5, 0, -3, 1.5, "2", True])
                if limit not in (None, 1, 2, 5) or limit is True:
                    with self.assertRaises(ValueError):
                        rank_congested_roads(data, limit)
                    continue
                result = rank_congested_roads(data, limit)
                keys = [(-item["score"], item["road_id"]) for item in result]
                self.assertEqual(keys, sorted(keys))
                self.assertEqual(
                    len(result), min(len(data["roads"]), limit or 100)
                )


if __name__ == "__main__":
    unittest.main()
