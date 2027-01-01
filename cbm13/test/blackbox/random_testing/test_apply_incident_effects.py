"""Black-box testing, random testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.traffic import apply_incident_effects


SEED = 7095
RUNS = 200


class ApplyIncidentEffectsRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: score is base + extra, never above 5, and extra
                #   counts active incidents.
                data = random_city(rng)
                for item in data["roads"]:
                    result = apply_incident_effects(data, item["id"])
                    active = [
                        one
                        for one in data["incidents"]
                        if one["active"] and one["road_id"] == item["id"]
                    ]
                    self.assertEqual(result["extra"], len(active))
                    self.assertIn(result["base"], (0, 1, 2, 3))
                    self.assertEqual(
                        result["score"],
                        min(5, result["base"] + result["extra"]),
                    )
                with self.assertRaises(ValueError):
                    apply_incident_effects(data, "R99")


if __name__ == "__main__":
    unittest.main()
