"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.congestion_summary
Tool: unittest, coverage.py

Range: high roads out of 4: heavy from 2 (half), moderate from 1, light at 0.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import congestion_summary


class CongestionSummaryBoundaryValueAnalysisTest(unittest.TestCase):

    def test_no_high(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: 0 of 4 high
        data = sample(roads=[road(f"R{n}") for n in range(1, 5)], traffic=[])
        # Expected: result["status"] is "light"
        # Actual: result["status"] is "light"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "light")

    def test_just_below_half(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: just below half: 1 of 4 high
        data = sample(
            roads=[road(f"R{n}") for n in range(1, 5)],
            traffic=[record("R1", "high")],
        )
        # Expected: result["status"] is "moderate"
        # Actual: result["status"] is "moderate"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "moderate")

    def test_at_half(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: exactly half: 2 of 4 high
        data = sample(
            roads=[road(f"R{n}") for n in range(1, 5)],
            traffic=[record("R1", "high"), record("R2", "high")],
        )
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "heavy")

    def test_just_above_half(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: just above half: 3 of 4 high
        data = sample(
            roads=[road(f"R{n}") for n in range(1, 5)],
            traffic=[record(f"R{n}", "high") for n in range(1, 4)],
        )
        # Expected: result["status"] is "heavy"
        # Actual: result["status"] is "heavy"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "heavy")

    def test_all_high(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: maximum: 4 of 4 high
        data = sample(
            roads=[road(f"R{n}") for n in range(1, 5)],
            traffic=[record(f"R{n}", "high") for n in range(1, 5)],
        )
        # Expected: result["high"] is 4
        # Actual: result["high"] is 4
        result = congestion_summary(data)
        self.assertEqual(result["high"], 4)
        self.assertEqual(result["status"], "heavy")

    def test_zero_roads(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: number of roads at 0
        data = sample(roads=[])
        # Expected: result["status"] is "no roads"
        # Actual: result["status"] is "no roads"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "no roads")

    def test_one_road(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.congestion_summary
        # Boundary value: number of roads just above 0: 1
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: result["status"] is "light"
        # Actual: result["status"] is "light"
        result = congestion_summary(data)
        self.assertEqual(result["status"], "light")


if __name__ == "__main__":
    unittest.main()
