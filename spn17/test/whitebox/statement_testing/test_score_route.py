"""White-box testing, statement testing.

Function: traffic_app.routes.score_route
Tool: unittest, coverage.py

The function has 20 statements. Together the tests below execute all of them:
20 / 20 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.routes import score_route


class ScoreRouteStatementTest(unittest.TestCase):

    def test_no_data(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Statements: 15 new, 15 of 20 covered so far (75%)
        data = sample()
        # Expected: 3.5
        # Actual: 3.5
        result = score_route(data, ["R6"])
        self.assertEqual(result, 3.5)

    def test_second_missing(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Statements: 2 new, 17 of 20 covered so far (85%)
        data = sample()
        # Expected: ValueError containing "R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "R8 does not exist"):
            score_route(data, ["R3", "R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Statements: 1 new, 18 of 20 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "at least one road"
        # Actual: ValueError: A route needs at least one road.
        with self.assertRaisesRegex(ValueError, "at least one road"):
            score_route(data, ())
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_blocked(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Statements: 1 new, 19 of 20 covered so far (95%)
        data = sample(incidents=[incident("N1", "R2", "high")])
        # Expected: ValueError containing "blocked by an incident"
        # Actual: ValueError: Road R2 is blocked by an incident.
        with self.assertRaisesRegex(ValueError, "blocked by an incident"):
            score_route(data, ["R2"])
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", "R2", "high")])
        )

    def test_not_joined(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.score_route
        # Statements: 1 new, 20 of 20 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "do not connect"
        # Actual: ValueError: Roads R2 and R6 do not connect.
        with self.assertRaisesRegex(ValueError, "do not connect"):
            score_route(data, ["R2", "R6"])
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
