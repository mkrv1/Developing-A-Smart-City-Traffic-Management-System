"""Black-box testing, random testing.

Function: traffic_app.traffic.flag_outdated_traffic
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.traffic import flag_outdated_traffic


SEED = 7095
RUNS = 200


class FlagOutdatedTrafficRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.flag_outdated_traffic
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: compare minutes since midnight. All random records
                #   are on 31 December.
                data = random_city(rng)
                hour, max_age = rng.randint(0, 23), rng.randint(1, 600)
                now = f"2026-12-31T{hour:02d}:00:00"
                latest = {}
                for item in data["traffic"]:
                    minutes = int(item["updated_at"][11:13]) * 60 + int(
                        item["updated_at"][14:16]
                    )
                    latest[item["road_id"]] = max(
                        minutes, latest.get(item["road_id"], 0)
                    )
                expected = sorted(
                    key
                    for key, minutes in latest.items()
                    if hour * 60 - minutes > max_age
                )
                self.assertEqual(
                    flag_outdated_traffic(data, now, max_age), expected
                )
                with self.assertRaises(ValueError):
                    flag_outdated_traffic(
                        data, now, rng.choice([0, -max_age, "5", None, True])
                    )


if __name__ == "__main__":
    unittest.main()
