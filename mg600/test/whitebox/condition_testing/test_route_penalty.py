"""White-box testing, condition testing.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] find_road(data, road_id) is None
    a=T: test_no_road
    a=F: test_medium

Condition 2:
    [a] incident["road_id"] != road_id
    a=T: test_medium
    a=F: test_medium

Condition 3:
    [a] incident["severity"] == "high"
    a=T: test_blocked
    a=F: test_medium
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyConditionTest(unittest.TestCase):

    def test_medium(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Conditions: 1: a=F; 2: a=F; 2: a=T; 3: a=F
        data = sample()
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_no_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            route_penalty(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_blocked(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Conditions: 3: a=T
        data = sample(incidents=[incident("N1", "R1", "high")])
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R1")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
