"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Limit: not given / below / above the number of roads / 0 / negative / not
        whole / bool.
    Scores: different / equal.
    Roads: none / some.
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsEquivalencePartitioningTest(unittest.TestCase):

    def test_no_limit(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: valid, limit not given, equal scores by ID
        data = sample()
        # Expected: [item["road_id"] for item in result] is ["R4", "R1", "R3",
        #   "R2", "R5", "R6", "R7"]
        # Actual: [item["road_id"] for item in result] is ["R4", "R1", "R3",
        #   "R2", "R5", "R6", "R7"]
        result = rank_congested_roads(data)
        self.assertEqual(
            [item["road_id"] for item in result],
            ["R4", "R1", "R3", "R2", "R5", "R6", "R7"],
        )

    def test_limit_two(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: valid, limit below number of roads
        data = sample()
        # Expected: [item["score"] for item in result] is [4, 3]
        # Actual: [item["score"] for item in result] is [4, 3]
        result = rank_congested_roads(data, 2)
        self.assertEqual([item["score"] for item in result], [4, 3])

    def test_limit_large(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: valid, limit above number of roads
        data = sample()
        # Expected: len(result) is 7
        # Actual: len(result) is 7
        result = rank_congested_roads(data, 50)
        self.assertEqual(len(result), 7)

    def test_no_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: valid, no roads
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = rank_congested_roads(data)
        self.assertEqual(result, [])

    def test_limit_negative(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: invalid, limit negative
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_limit_decimal(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: invalid, limit not whole
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, 2.0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_limit_bool(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Class: invalid, limit is a bool
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, True)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
