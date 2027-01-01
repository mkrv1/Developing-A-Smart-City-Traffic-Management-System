"""Black-box testing, random testing.

Function: traffic_app.traffic.record_traffic
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import LEVELS, random_city
from traffic_app.traffic import record_traffic


SEED = 7095
RUNS = 200


class RecordTrafficRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.record_traffic
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a record is added only when the road, level and
                #   time are all valid.
                data = random_city(rng)
                known = [item["id"] for item in data["roads"]]
                count = len(data["traffic"])
                road_id = rng.choice(["R1", "R2", "R9"])
                level = rng.choice(LEVELS + ["busy"])
                time = rng.choice(
                    [
                        "2026-12-31T10:00:00",
                        "2027-01-01T00:00:00",
                        "noon",
                        "2026-12-31T10:00:00+02:00",
                    ]
                )
                if (
                    road_id in known
                    and level != "busy"
                    and time.endswith(":00:00")
                ):
                    record_traffic(data, road_id, level, time)
                    self.assertEqual(len(data["traffic"]), count + 1)
                else:
                    with self.assertRaises(ValueError):
                        record_traffic(data, road_id, level, time)
                    self.assertEqual(len(data["traffic"]), count)


if __name__ == "__main__":
    unittest.main()
