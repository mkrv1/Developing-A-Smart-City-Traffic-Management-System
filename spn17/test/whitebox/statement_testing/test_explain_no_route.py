"""White-box testing, statement testing.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

The function has 11 statements. Together the tests below execute all of them:
11 / 11 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, road, sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteStatementTest(unittest.TestCase):

    def test_blocked(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Statements: 7 new, 7 of 11 covered so far (63%)
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "All routes are blocked by incidents.")

    def test_no_start(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Statements: 1 new, 8 of 11 covered so far (72%)
        data = sample()
        # Expected: "Unknown intersection: X."
        # Actual: "Unknown intersection: X."
        result = explain_no_route(data, "X", "I1")
        self.assertEqual(result, "Unknown intersection: X.")

    def test_same(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Statements: 1 new, 9 of 11 covered so far (81%)
        data = sample()
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = explain_no_route(data, "I3", "I3")
        self.assertEqual(result, "Start and end are the same.")

    def test_no_roads(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Statements: 1 new, 10 of 11 covered so far (90%)
        data = sample(roads=[])
        # Expected: "No roads connect I1 and I2."
        # Actual: "No roads connect I1 and I2."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "No roads connect I1 and I2.")

    def test_open(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Statements: 1 new, 11 of 11 covered so far (100%)
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "A route is available.")


if __name__ == "__main__":
    unittest.main()
