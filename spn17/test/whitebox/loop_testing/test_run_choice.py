"""White-box testing, loop testing.

Function: traffic_app.menu.run_choice
Tool: unittest, coverage.py

Loop under test: option 3 runs the loop over the n roads in congestion_summary.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.menu import run_choice


class RunChoiceLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: "City traffic: no roads. Low 0, medium 0, high 0, no data
        #   0."
        # Actual: "City traffic: no roads. Low 0, medium 0, high 0, no data 0."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: no roads. Low 0, medium 0, high 0, no data 0.",
        )

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Passes through the loop: 1
        data = sample(roads=[road("R1")])
        # Expected: "City traffic: light. Low 0, medium 1, high 0, no data 0."
        # Actual: "City traffic: light. Low 0, medium 1, high 0, no data 0."
        result = run_choice(data, 3)
        self.assertEqual(
            result, "City traffic: light. Low 0, medium 1, high 0, no data 0."
        )

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Passes through the loop: 2
        data = sample(roads=[road("R1"), road("R4")])
        # Expected: "City traffic: heavy. Low 0, medium 1, high 1, no data 0."
        # Actual: "City traffic: heavy. Low 0, medium 1, high 1, no data 0."
        result = run_choice(data, 3)
        self.assertEqual(
            result, "City traffic: heavy. Low 0, medium 1, high 1, no data 0."
        )

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.run_choice
        # Passes through the loop: n = 7
        data = sample()
        # Expected: "City traffic: moderate. Low 2, medium 2, high 1, no data
        #   2."
        # Actual: "City traffic: moderate. Low 2, medium 2, high 1, no data 2."
        result = run_choice(data, 3)
        self.assertEqual(
            result,
            "City traffic: moderate. Low 2, medium 2, high 1, no data 2.",
        )


if __name__ == "__main__":
    unittest.main()
