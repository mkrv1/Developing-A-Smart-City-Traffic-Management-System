"""Black-box testing, random testing.

Function: traffic_app.traffic.validate_level
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import LEVELS
from traffic_app.traffic import validate_level


SEED = 7095
RUNS = 200


class ValidateLevelRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: any mix of case and spaces is accepted, any other
                #   word is not.
                level = rng.choice(LEVELS)
                typed = "".join(
                    rng.choice([letter.upper(), letter]) for letter in level
                )
                typed = (
                    " " * rng.randint(0, 3) + typed + " " * rng.randint(0, 3)
                )
                self.assertEqual(validate_level(typed), level)
                word = "".join(
                    rng.choice("abcxyz ") for _ in range(rng.randint(0, 6))
                )
                with self.assertRaises(ValueError):
                    validate_level(word)
                with self.assertRaises(ValueError):
                    validate_level(rng.choice([None, 1, 2.5, [], True]))


if __name__ == "__main__":
    unittest.main()
