"""White-box testing, branch testing.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] start is not an intersection
    [2] end is not an intersection
    [3] start == end
    [4] there is no route even without incidents
    [5] there is no route with incidents

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F.
"""

import unittest

from testing_helpers import incident, road, sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteBranchTest(unittest.TestCase):

    def test_blocked(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # New branches: 1F, 2F, 3F, 4F, 5T
        data = sample(
            roads=[road("R1")], incidents=[incident("N1", severity="high")]
        )
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "All routes are blocked by incidents.")

    def test_no_start(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # New branches: 1T
        data = sample()
        # Expected: "Unknown intersection: X."
        # Actual: "Unknown intersection: X."
        result = explain_no_route(data, "X", "I1")
        self.assertEqual(result, "Unknown intersection: X.")

    def test_no_end(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # New branches: 2T
        data = sample()
        # Expected: "Unknown intersection: Y."
        # Actual: "Unknown intersection: Y."
        result = explain_no_route(data, "I2", "Y")
        self.assertEqual(result, "Unknown intersection: Y.")

    def test_same(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # New branches: 3T
        data = sample()
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = explain_no_route(data, "I3", "I3")
        self.assertEqual(result, "Start and end are the same.")

    def test_no_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # New branches: 4T
        data = sample(roads=[])
        # Expected: "No roads connect I1 and I2."
        # Actual: "No roads connect I1 and I2."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "No roads connect I1 and I2.")

    def test_open(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # New branches: 5F
        data = sample(roads=[road("R1")], incidents=[])
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I2")
        self.assertEqual(result, "A route is available.")


if __name__ == "__main__":
    unittest.main()
