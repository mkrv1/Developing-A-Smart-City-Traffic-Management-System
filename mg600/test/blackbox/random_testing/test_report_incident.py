"""Black-box testing, random testing.

Function: traffic_app.incidents.report_incident
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import LEVELS, sample
from traffic_app.incidents import report_incident


SEED = 7095
RUNS = 200


class ReportIncidentRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: a valid report adds one active incident, an invalid
                #   one adds nothing.
                data = sample()
                incident_id, road_id = rng.choice(
                    ["N1", "N8", "N9"]
                ), rng.choice(["R1", "R7", "R9"])
                severity, text = rng.choice(
                    LEVELS + ["huge"]
                ), "x" * rng.randint(3, 10)
                if (
                    incident_id != "N1"
                    and road_id != "R9"
                    and severity != "huge"
                    and len(text) >= 5
                ):
                    self.assertTrue(
                        report_incident(
                            data, incident_id, road_id, text, severity
                        )["active"]
                    )
                    self.assertEqual(len(data["incidents"]), 5)
                else:
                    with self.assertRaises(ValueError):
                        report_incident(
                            data, incident_id, road_id, text, severity
                        )
                    self.assertEqual(len(data["incidents"]), 4)


if __name__ == "__main__":
    unittest.main()
