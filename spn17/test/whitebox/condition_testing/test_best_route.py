"""White-box testing, condition testing.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] ranked
    a=T: test_found
    a=F: test_no_route
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteConditionTest(unittest.TestCase):

    def test_no_route(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Conditions: 1: a=F
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_found(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Conditions: 1: a=T
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})


if __name__ == "__main__":
    unittest.main()
