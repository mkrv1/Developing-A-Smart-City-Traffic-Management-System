"""Black-box testing, random testing.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import LEVELS, random_city
from traffic_app.incidents import incident_priority


SEED = 7095
RUNS = 200


class IncidentPriorityRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: resolving an incident gives "none"; higher severity
                #   never lowers priority.
                data = random_city(rng)
                order = ["low", "medium", "high", "critical"]
                for item in data["incidents"]:
                    if not item["active"]:
                        self.assertEqual(
                            incident_priority(data, item["id"]), "none"
                        )
                        continue
                    ranks = []
                    for severity in LEVELS:
                        item["severity"] = severity
                        ranks.append(
                            order.index(incident_priority(data, item["id"]))
                        )
                    self.assertEqual(ranks, sorted(ranks))
                    self.assertEqual(ranks[1], ranks[0] + 1)
                with self.assertRaises(ValueError):
                    incident_priority(data, "N99")


if __name__ == "__main__":
    unittest.main()
