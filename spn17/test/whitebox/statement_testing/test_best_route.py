"""White-box testing, statement testing.

Function: traffic_app.routes.best_route
Tool: unittest, coverage.py

The function and its helpers (_rank_routes) have 7 statements. Together the
tests below execute all of them: 7 / 7 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import best_route


class BestRouteStatementTest(unittest.TestCase):

    def test_no_route(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Statements: 6 new, 6 of 7 covered so far (85%)
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = best_route(data, "I1", "I2")
        self.assertIsNone(result)

    def test_found(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Statements: 1 new, 7 of 7 covered so far (100%)
        data = sample(roads=[road("R1")], traffic=[], incidents=[])
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = best_route(data, "I1", "I2")
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})


if __name__ == "__main__":
    unittest.main()
