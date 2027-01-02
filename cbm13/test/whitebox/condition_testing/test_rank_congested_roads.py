"""White-box testing, condition testing.

Function: traffic_app.traffic.rank_congested_roads
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] limit is not None
    a=T: test_too_small
    a=F: test_no_limit

Condition 2:
    [a] isinstance(limit, int)
    [b] isinstance(limit, bool)
    a=T b=T: test_limit_bool
    a=T b=F: test_too_small
    a=F b=T: impossible, every bool is also an int in Python
    a=F b=F: test_not_whole

Condition 3:
    [a] limit <= 0
    a=T: test_too_small
    a=F: test_limited
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import rank_congested_roads


class RankCongestedRoadsConditionTest(unittest.TestCase):

    def test_too_small(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Conditions: 1: a=T; 2: a=T b=F; 3: a=T
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Limit must be greater than 0.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            rank_congested_roads(data, -5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_limit(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Conditions: 1: a=F
        data = sample(
            roads=[road("R2"), road("R1")],
            traffic=[record("R2")],
            incidents=[],
        )
        # Expected: [item["road_id"] for item in result] is ["R2", "R1"]
        # Actual: [item["road_id"] for item in result] is ["R2", "R1"]
        result = rank_congested_roads(data)
        self.assertEqual([item["road_id"] for item in result], ["R2", "R1"])

    def test_not_whole(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Conditions: 2: a=F b=F
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, "3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_limited(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Conditions: 3: a=F
        data = sample()
        # Expected: [item["road_id"] for item in result] is ["R4", "R1", "R3"]
        # Actual: [item["road_id"] for item in result] is ["R4", "R1", "R3"]
        result = rank_congested_roads(data, 3)
        self.assertEqual(
            [item["road_id"] for item in result], ["R4", "R1", "R3"]
        )

    def test_limit_bool(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.rank_congested_roads
        # Conditions: 2: a=T b=T
        data = sample()
        # Expected: ValueError containing "whole number"
        # Actual: ValueError: Limit must be a whole number.
        with self.assertRaisesRegex(ValueError, "whole number"):
            rank_congested_roads(data, True)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
