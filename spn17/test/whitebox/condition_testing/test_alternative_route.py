"""White-box testing, condition testing.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] len(ranked) < 2
    a=T: test_too_few
    a=F: test_found
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import alternative_route


class AlternativeRouteConditionTest(unittest.TestCase):

    def test_too_few(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Conditions: 1: a=T
        data = sample(roads=[road("R1", "I1", "I3")])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I3")
        self.assertIsNone(result)

    def test_found(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Conditions: 1: a=F
        data = sample(
            roads=[road("R1", distance=3), road("R2", distance=2)],
            traffic=[],
            incidents=[],
        )
        # Expected: {"roads": ["R1"], "score": 3.0}
        # Actual: {"roads": ["R1"], "score": 3.0}
        result = alternative_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 3.0})


if __name__ == "__main__":
    unittest.main()
