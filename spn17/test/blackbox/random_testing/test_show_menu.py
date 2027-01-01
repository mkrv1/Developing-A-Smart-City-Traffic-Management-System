"""Black-box testing, random testing.

Function: traffic_app.menu.show_menu
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import json
import random
import unittest

from testing_helpers import menu_session, sample


SEED = 7095
RUNS = 200


class ShowMenuRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: any typed choices are survived, and the menu shows
                #   once per choice.
                choices = [
                    rng.choice(["", "0", "3", "abc", "9", "2.5"])
                    for _ in range(rng.randint(0, 6))
                ]
                saved = rng.choice([None, json.dumps(sample())])
                result = menu_session(choices + ["5"], saved)
                self.assertEqual(
                    result["output"].count("5. Exit"), len(choices) + 1
                )
                errors = len([choice for choice in choices if choice != "3"])
                self.assertEqual(result["output"].count("Error: "), errors)
                self.assertEqual(result["saved"], sample())


if __name__ == "__main__":
    unittest.main()
