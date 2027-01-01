"""Black-box testing, random testing.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import LEVELS, incident, sample
from traffic_app.incidents import validate_incident


SEED = 7095
RUNS = 200


class ValidateIncidentRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: one randomly chosen fault makes a valid incident
                #   invalid.
                data = sample()
                new = incident(
                    "N9",
                    rng.choice(data["roads"])["id"],
                    rng.choice(LEVELS),
                    rng.random() < 0.5,
                )
                new["description"] = "x" * rng.randint(5, 200)
                self.assertTrue(validate_incident(data, new))
                fault = rng.choice(
                    [
                        {"id": ""},
                        {"id": "N1"},
                        {"road_id": "R99"},
                        {"description": 7},
                        {"description": "x" * rng.randint(0, 4)},
                        {"description": "x" * rng.randint(201, 400)},
                        {"severity": "huge"},
                        {"active": "no"},
                    ]
                )
                with self.assertRaises(ValueError):
                    validate_incident(data, dict(new, **fault))
                del new[rng.choice(list(new))]
                with self.assertRaises(ValueError):
                    validate_incident(data, new)
                with self.assertRaises(ValueError):
                    validate_incident(data, rng.choice([None, 4, "text", []]))


if __name__ == "__main__":
    unittest.main()
