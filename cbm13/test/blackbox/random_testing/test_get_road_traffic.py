"""Black-box testing, random testing.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.traffic import get_road_traffic


SEED = 7095
RUNS = 200


class GetRoadTrafficRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: the largest time among the road's records.
                data = random_city(rng)
                road_id = f"R{rng.randint(1, 8)}"
                if road_id not in [item["id"] for item in data["roads"]]:
                    with self.assertRaises(ValueError):
                        get_road_traffic(data, road_id)
                    continue
                times = [
                    item["updated_at"]
                    for item in data["traffic"]
                    if item["road_id"] == road_id
                ]
                result = get_road_traffic(data, road_id)
                if times:
                    self.assertEqual(result["updated_at"], max(times))
                else:
                    self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
