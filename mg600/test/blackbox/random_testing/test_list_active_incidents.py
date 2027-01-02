"""Black-box testing, random testing.

Function: traffic_app.incidents.list_active_incidents
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.incidents import list_active_incidents


SEED = 7095
RUNS = 200


class ListActiveIncidentsRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Oracle: the sorted IDs of incidents whose active flag is set.
                data = random_city(rng)
                expected = sorted(
                    item["id"] for item in data["incidents"] if item["active"]
                )
                self.assertEqual(
                    [item["id"] for item in list_active_incidents(data)],
                    expected,
                )


if __name__ == "__main__":
    unittest.main()
