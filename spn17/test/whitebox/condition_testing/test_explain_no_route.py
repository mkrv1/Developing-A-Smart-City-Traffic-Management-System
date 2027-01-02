"""White-box testing, condition testing.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] place not in road_map
    a=T: test_no_start
    a=F: test_blocked

Condition 2:
    [a] start == end
    a=T: test_same
    a=F: test_blocked

Condition 3:
    [a] find_routes(dict(data, incidents=[]), start, end)
    a=T: test_blocked
    a=F: test_no_roads

Condition 4:
    [a] find_routes(data, start, end)
    a=T: test_open
    a=F: test_blocked
"""

import unittest

from testing_helpers import incident, road, sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteConditionTest(unittest.TestCase):

    def test_blocked(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Conditions: 1: a=F; 2: a=F; 3: a=T; 4: a=F
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "All routes are blocked by incidents.")

    def test_no_start(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Conditions: 1: a=T
        data = sample()
        # Expected: "Unknown intersection: X."
        # Actual: "Unknown intersection: X."
        result = explain_no_route(data, "X", "I1")
        self.assertEqual(result, "Unknown intersection: X.")

    def test_same(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Conditions: 2: a=T
        data = sample()
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = explain_no_route(data, "I3", "I3")
        self.assertEqual(result, "Start and end are the same.")

    def test_no_roads(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Conditions: 3: a=F
        data = sample(roads=[])
        # Expected: "No roads connect I1 and I2."
        # Actual: "No roads connect I1 and I2."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "No roads connect I1 and I2.")

    def test_open(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Conditions: 4: a=T
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "A route is available.")


if __name__ == "__main__":
    unittest.main()
