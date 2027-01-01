"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

Range: limit, valid range 1 or more (a = 1); the sample data has 7 roads.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: random low value less than a: -25
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -25)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: just below a: 0
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: a itself: 1
        data = sample()
        # Expected: len(result) is 1
        # Actual: len(result) is 1
        result = rank_congested_roads(data, 1)
        self.assertEqual(len(result), 1)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: just above a: 2
        data = sample()
        # Expected: len(result) is 2
        # Actual: len(result) is 2
        result = rank_congested_roads(data, 2)
        self.assertEqual(len(result), 2)

    def test_just_below_roads(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: just below the number of roads: 6
        data = sample()
        # Expected: len(result) is 6
        # Actual: len(result) is 6
        result = rank_congested_roads(data, 6)
        self.assertEqual(len(result), 6)

    def test_at_roads(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: exactly the number of roads: 7
        data = sample()
        # Expected: len(result) is 7
        # Actual: len(result) is 7
        result = rank_congested_roads(data, 7)
        self.assertEqual(len(result), 7)

    def test_just_above_roads(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: just above the number of roads: 8
        data = sample()
        # Expected: len(result) is 7
        # Actual: len(result) is 7
        result = rank_congested_roads(data, 8)
        self.assertEqual(len(result), 7)

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Boundary value: random high value: 900
        data = sample()
        # Expected: len(result) is 7
        # Actual: len(result) is 7
        result = rank_congested_roads(data, 900)
        self.assertEqual(len(result), 7)


if __name__ == "__main__":
    unittest.main()
