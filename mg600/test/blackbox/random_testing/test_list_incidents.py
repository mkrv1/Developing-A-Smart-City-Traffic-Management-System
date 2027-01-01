"""Black-box testing, random testing.

Function: traffic_app.incidents.list_incidents
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.incidents import list_incidents


SEED = 7095
RUNS = 200


class ListIncidentsRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: the result holds the same incidents in ID order.
                data = random_city(rng)
                result = list_incidents(data)
                ids = [item["id"] for item in result]
                self.assertEqual(ids, sorted(ids))
                self.assertCountEqual(result, data["incidents"])


if __name__ == "__main__":
    unittest.main()
