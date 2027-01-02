"""Black-box testing, random testing.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.incidents import incident_summary


SEED = 7095
RUNS = 200


class IncidentSummaryRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: the counts add up and match the data.
                data = random_city(rng)
                result = incident_summary(data)
                self.assertEqual(result["total"], len(data["incidents"]))
                self.assertEqual(
                    result["active"] + result["resolved"], result["total"]
                )
                self.assertEqual(
                    sum(result["active_by_severity"].values()),
                    result["active"],
                )
                roads = {
                    item["road_id"]
                    for item in data["incidents"]
                    if item["active"]
                }
                self.assertEqual(result["roads_affected"], sorted(roads))


if __name__ == "__main__":
    unittest.main()
