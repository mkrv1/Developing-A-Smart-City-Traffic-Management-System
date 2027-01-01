"""Black-box testing, random testing.

Function: traffic_app.storage.empty_data
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from traffic_app.storage import empty_data


SEED = 7095
RUNS = 200


class EmptyDataRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: changing one result never changes the next one.
                first = empty_data()
                first[rng.choice(list(first))].append(rng.random())
                self.assertEqual(list(empty_data().values()), [[], [], [], []])


if __name__ == "__main__":
    unittest.main()
