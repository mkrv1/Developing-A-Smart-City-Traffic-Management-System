"""White-box testing, loop testing.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

Loop under test: for road in roads, n roads.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "no roads")

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Passes through the loop: 1
        data = sample(roads=[road("R1")], traffic=[record("R1")])
        # Expected: result["low"] is 1
        # Actual: result["low"] is 1
        result = congestion_summary(data)
        self.assertEqual(result["low"], 1)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Passes through the loop: 2
        data = sample(
            roads=[road("R1"), road("R2")],
            traffic=[record("R1"), record("R2")],
        )
        # Expected: result["low"] is 2
        # Actual: result["low"] is 2
        result = congestion_summary(data)
        self.assertEqual(result["low"], 2)

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Passes through the loop: n = 7
        data = sample()
        # Expected: {"low": 2, "medium": 2, "high": 1, "no_data": 2, "status":
        #   "moderate"}
        # Actual: {"low": 2, "medium": 2, "high": 1, "no_data": 2, "status":
        #   "moderate"}
        result = congestion_summary(data)
        self.assertEqual(
            result,
            {
                "low": 2,
                "medium": 2,
                "high": 1,
                "no_data": 2,
                "status": "moderate",
            },
        )


if __name__ == "__main__":
    unittest.main()
