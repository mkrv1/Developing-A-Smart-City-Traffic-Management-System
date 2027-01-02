"""Black-box testing, equivalence partitioning.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Start and end: known / unknown / same.
    Roads: connected / not connected.
    Incidents: none blocking / all routes blocked.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteEquivalencePartitioningTest(unittest.TestCase):

    def test_available(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Class: valid, connected, not all blocked
        data = sample()
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I4")
        self.assertEqual(result, "A route is available.")

    def test_unknown_start(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Class: valid, start unknown
        data = sample()
        # Expected: "Unknown intersection: I8."
        # Actual: "Unknown intersection: I8."
        result = explain_no_route(data, "I8", "I9")
        self.assertEqual(result, "Unknown intersection: I8.")

    def test_unknown_end(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Class: valid, end unknown
        data = sample()
        # Expected: "Unknown intersection: I9."
        # Actual: "Unknown intersection: I9."
        result = explain_no_route(data, "I1", "I9")
        self.assertEqual(result, "Unknown intersection: I9.")

    def test_same_place(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Class: valid, start = end
        data = sample()
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = explain_no_route(data, "I1", "I1")
        self.assertEqual(result, "Start and end are the same.")

    def test_not_connected(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Class: valid, not connected
        data = sample(roads=[road("R1")])
        # Expected: "No roads connect I1 and I3."
        # Actual: "No roads connect I1 and I3."
        result = explain_no_route(data, "I1", "I3")
        self.assertEqual(result, "No roads connect I1 and I3.")

    def test_all_blocked(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Class: valid, every route blocked
        data = sample(roads=[road("R4", "I3", "I4")])
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I3", "I4")
        self.assertEqual(result, "All routes are blocked by incidents.")


if __name__ == "__main__":
    unittest.main()
