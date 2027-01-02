"""White-box testing, statement testing.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

The function has 10 statements. Together the tests below execute all of them:
10 / 10 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyStatementTest(unittest.TestCase):

    def test_medium(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Statements: 8 new, 8 of 10 covered so far (80%)
        data = sample()
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_no_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Statements: 1 new, 9 of 10 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            route_penalty(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_blocked(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Statements: 1 new, 10 of 10 covered so far (100%)
        data = sample(incidents=[incident("N1", "R1", "high")])
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R1")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
