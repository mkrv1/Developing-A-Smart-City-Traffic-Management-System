"""Black-box testing, random testing.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city, save_and_read
from traffic_app.storage import save_data


SEED = 7095
RUNS = 200


class SaveDataRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: what is saved is what is read back.
                data = random_city(rng)
                path = rng.choice(["data.json", "folder/data.json"])
                self.assertEqual(save_and_read(data, path), data)
                with self.assertRaises(ValueError):
                    save_data(rng.choice(["", " ", None, 3]), data)
                with self.assertRaises(ValueError):
                    save_and_read(rng.choice([None, [], "text", 5]))
                del data[rng.choice(list(data))]
                with self.assertRaises(ValueError):
                    save_and_read(data)


if __name__ == "__main__":
    unittest.main()
