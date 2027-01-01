"""Black-box testing, random testing.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.incidents import resolve_incident


SEED = 7095
RUNS = 200


class ResolveIncidentRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: an active incident can be resolved exactly once.
                data = random_city(rng)
                incident_id = f"N{rng.randint(1, 7)}"
                active = [
                    item["id"] for item in data["incidents"] if item["active"]
                ]
                if incident_id in active:
                    self.assertFalse(
                        resolve_incident(data, incident_id)["active"]
                    )
                with self.assertRaises(ValueError):
                    resolve_incident(data, incident_id)


if __name__ == "__main__":
    unittest.main()
