"""Black-box testing, random testing.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import LEVELS, sample, with_input
from traffic_app.menu import run_choice


SEED = 7095
RUNS = 200


class RunChoiceRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: every option returns a message, and valid input is
                #   stored in the data.
                data = sample()
                road_id, level = f"R{rng.randint(1, 7)}", rng.choice(LEVELS)
                time = rng.choice(["", "2026-12-31T10:00:00"])
                self.assertIn(
                    level,
                    with_input([road_id, level, time], run_choice, data, 1),
                )
                self.assertEqual(data["traffic"][-1]["road_id"], road_id)
                self.assertIn(
                    "N8",
                    with_input(
                        ["N8", road_id, "Random incident", level],
                        run_choice,
                        data,
                        2,
                    ),
                )
                self.assertEqual(data["incidents"][-1]["severity"], level)
                self.assertTrue(
                    run_choice(data, 3).startswith("City traffic: ")
                )
                start, end = rng.sample(["I1", "I2", "I3", "I4", "I5"], 2)
                self.assertRegex(
                    with_input([start, end], run_choice, data, 4),
                    "^(Best route|No route)",
                )
                data["roads"] = []
                self.assertRegex(
                    with_input([start, end], run_choice, data, 4), "^No route"
                )
                self.assertEqual(run_choice(data, 5), "Goodbye.")
                with self.assertRaises(ValueError):
                    run_choice(data, rng.choice([0, -1, 6, 99]))


if __name__ == "__main__":
    unittest.main()
