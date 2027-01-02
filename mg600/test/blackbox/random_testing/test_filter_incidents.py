"""Black-box testing, random testing.

Function: traffic_app.incidents.filter_incidents
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.incidents import filter_incidents


SEED = 7095
RUNS = 200


class FilterIncidentsRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: a simple list filter written independently of the
                #   function.
                data = random_city(rng)
                road_id = rng.choice([None, "R1", "R2", "R9"])
                severity = rng.choice([None, "low", "high", "huge"])
                if severity == "huge":
                    with self.assertRaises(ValueError):
                        filter_incidents(data, road_id, severity)
                    continue
                expected = sorted(
                    item["id"]
                    for item in data["incidents"]
                    if road_id in (None, item["road_id"])
                    and severity in (None, item["severity"])
                )
                self.assertEqual(
                    [
                        item["id"]
                        for item in filter_incidents(data, road_id, severity)
                    ],
                    expected,
                )


if __name__ == "__main__":
    unittest.main()
