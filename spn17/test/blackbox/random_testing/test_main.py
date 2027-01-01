"""Black-box testing, random testing.

Function: main.main
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import main_session


SEED = 7095
RUNS = 200


class MainRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: main never crashes, whatever text is in the working
                #   file.
                text = "".join(
                    rng.choice('{}[]",:ab1 ') for _ in range(rng.randint(1, 8))
                )
                output = main_session(["5"], text)["output"]
                self.assertRegex(output, "Could not start: |Goodbye.")


if __name__ == "__main__":
    unittest.main()
