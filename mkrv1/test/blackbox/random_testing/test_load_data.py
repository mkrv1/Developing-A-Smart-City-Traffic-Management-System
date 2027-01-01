"""Black-box testing, random testing.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import json
import random
import unittest

from testing_helpers import load_text, random_city
from traffic_app.storage import empty_data, load_data


SEED = 7095
RUNS = 200


class LoadDataRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: valid data loads unchanged, and a damaged file is
                #   always rejected.
                data = random_city(rng)
                text = json.dumps(data)
                self.assertEqual(load_text(text), data)
                with self.assertRaises(ValueError):
                    load_text(text[: rng.randint(0, len(text) - 1)])
                with self.assertRaises(ValueError):
                    load_text(json.dumps(dict(data, roads=rng.randint(0, 9))))
                with self.assertRaises(ValueError):
                    load_text(json.dumps(rng.choice([1, "text", [], None])))
                with self.assertRaises(ValueError):
                    load_data(rng.choice(["", " ", None, 3]))
                self.assertEqual(
                    load_data(f"missing_{rng.random()}.json"), empty_data()
                )


if __name__ == "__main__":
    unittest.main()
