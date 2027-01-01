"""Black-box testing, random testing.

Function: traffic_app.menu.read_choice
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from traffic_app.menu import read_choice


SEED = 7095
RUNS = 200


class ReadChoiceRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: only the numbers 1 to 5 are accepted.
                number = rng.randint(-10, 15)
                typed = (
                    " " * rng.randint(0, 2)
                    + str(number)
                    + " " * rng.randint(0, 2)
                )
                if 1 <= number <= 5:
                    self.assertEqual(read_choice(typed), number)
                else:
                    with self.assertRaises(ValueError):
                        read_choice(typed)
                word = "".join(
                    rng.choice("abc .!") for _ in range(rng.randint(0, 5))
                )
                with self.assertRaises(ValueError):
                    read_choice(word)


if __name__ == "__main__":
    unittest.main()
