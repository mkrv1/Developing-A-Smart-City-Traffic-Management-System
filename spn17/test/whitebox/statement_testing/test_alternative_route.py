"""White-box testing, statement testing.

Function: traffic_app.routes.alternative_route
Tool: unittest, coverage.py

The function has 4 statements. Together the tests below execute all of them: 4
/ 4 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import alternative_route


class AlternativeRouteStatementTest(unittest.TestCase):

    def test_too_few(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Statements: 3 new, 3 of 4 covered so far (75%)
        data = sample(roads=[road("R1", "I1", "I3")])
        # Expected: None
        # Actual: None
        result = alternative_route(data, "I1", "I3")
        self.assertIsNone(result)

    def test_found(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Statements: 1 new, 4 of 4 covered so far (100%)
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
