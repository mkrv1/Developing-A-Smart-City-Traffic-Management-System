"""Black-box testing, random testing.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

The inputs are random but constrained to useful ranges. The fixed seed gives
the same inputs in every run.
"""

import random
import unittest

from testing_helpers import random_city
from traffic_app.traffic import congestion_summary


SEED = 7095
RUNS = 200


class CongestionSummaryRandomTest(unittest.TestCase):

    def test_random_inputs(self):
        # Technique: random testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Expected: the property below holds for all 200 random inputs
        # Actual: it holds for all 200
        rng = random.Random(SEED)
        for run in range(RUNS):
            with self.subTest(run=run):
                # Property: every road is counted once and the status matches
                #   the share of high roads.
                data = random_city(rng)
                result = congestion_summary(data)
                total = len(data["roads"])
                self.assertEqual(
                    result["low"]
                    + result["medium"]
                    + result["high"]
                    + result["no_data"],
                    total,
                )
                if total == 0:
                    expected = "no roads"
                elif result["high"] / total >= 0.5:
                    expected = "heavy"
                else:
                    expected = "moderate" if result["high"] else "light"
                self.assertEqual(result["status"], expected)


if __name__ == "__main__":
    unittest.main()
