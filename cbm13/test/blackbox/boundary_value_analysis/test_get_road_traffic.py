"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.get_road_traffic
Tool: unittest, coverage.py

Range: time of the second record against the first at 09:30.
"""

import unittest

from testing_helpers import record, sample
from traffic_app.traffic import get_road_traffic


class GetRoadTrafficBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Boundary value: much older: 01:00
        data = sample(
            traffic=[
                record("R1", "high", "09:30"),
                record("R1", "low", "01:00"),
            ]
        )
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_just_below(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Boundary value: just older: 09:29
        data = sample(
            traffic=[
                record("R1", "high", "09:30"),
                record("R1", "low", "09:29"),
            ]
        )
        # Expected: result["level"] is "high"
        # Actual: result["level"] is "high"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "high")

    def test_equal(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Boundary value: same time: 09:30, the last recorded wins
        data = sample(
            traffic=[
                record("R1", "high", "09:30"),
                record("R1", "low", "09:30"),
            ]
        )
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_just_above(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Boundary value: just newer: 09:31
        data = sample(
            traffic=[
                record("R1", "high", "09:30"),
                record("R1", "low", "09:31"),
            ]
        )
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Boundary value: much newer: 23:00
        data = sample(
            traffic=[
                record("R1", "high", "09:30"),
                record("R1", "low", "23:00"),
            ]
        )
        # Expected: result["level"] is "low"
        # Actual: result["level"] is "low"
        result = get_road_traffic(data, "R1")
        self.assertEqual(result["level"], "low")

    def test_no_record(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.get_road_traffic
        # Boundary value: number of records at 0
        data = sample(traffic=[])
        # Expected: None
        # Actual: None
        result = get_road_traffic(data, "R1")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
