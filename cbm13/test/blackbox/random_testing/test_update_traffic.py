"""Black-box testing, random testing.

Function: traffic_app.traffic.update_traffic
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import copy
import random
import unittest

from testing_helpers import LEVELS, random_city
from traffic_app.traffic import update_traffic


SEED = 7095
RUNS = 200


class UpdateTrafficRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.update_traffic
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: an update never adds a record, and fails if it is
                #   older than the latest.
                data = random_city(rng)
                road_id = f"R{rng.randint(1, 5)}"
                level = rng.choice(LEVELS)
                time = f"2026-12-31T{rng.randint(0, 23):02d}:30:00"
                times = [
                    item["updated_at"]
                    for item in data["traffic"]
                    if item["road_id"] == road_id
                ]
                before = copy.deepcopy(data)
                if times and time >= max(times):
                    result = update_traffic(data, road_id, level, time)
                    self.assertEqual(
                        (result["level"], result["updated_at"]), (level, time)
                    )
                    self.assertEqual(
                        len(data["traffic"]), len(before["traffic"])
                    )
                else:
                    with self.assertRaises(ValueError):
                        update_traffic(data, road_id, level, time)
                    self.assertEqual(data, before)


if __name__ == "__main__":
    unittest.main()
