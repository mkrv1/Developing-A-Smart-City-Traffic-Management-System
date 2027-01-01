"""White-box testing, condition testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] get_road_traffic(data, road["id"]) is None
    a=T: test_some_without
    a=F: test_some_without
"""

import unittest

from testing_helpers import sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficConditionTest(unittest.TestCase):

    def test_some_without(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Conditions: 1: a=F; 1: a=T
        data = sample()
        # Expected: ["R6", "R7"]
        # Actual: ["R6", "R7"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R6", "R7"])


if __name__ == "__main__":
    unittest.main()
