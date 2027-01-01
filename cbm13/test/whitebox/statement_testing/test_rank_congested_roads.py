"""White-box testing, statement testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

The function has 8 statements. Together the tests below execute all of them: 8
/ 8 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsStatementTest(unittest.TestCase):

    def test_limited(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Statements: 6 new, 6 of 8 covered so far (75%)
        data = sample()
        # Expected: [item["road_id"] for item in result] is ["R4", "R1", "R3"]
        # Actual: [item["road_id"] for item in result] is ["R4", "R1", "R3"]
        result = rank_congested_roads(data, 3)
        self.assertEqual(
            [item["road_id"] for item in result], ["R4", "R1", "R3"]
        )

    def test_not_whole(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Statements: 1 new, 7 of 8 covered so far (87%)
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, "3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_too_small(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Statements: 1 new, 8 of 8 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -5)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
