"""White-box testing, loop testing.

Function: traffic_app.routes.explain_no_route
Tool: unittest, coverage.py

Loop under test: for place in (start, end), n = 2; it stops at the first
unknown place.
"""

import unittest

from testing_helpers import sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteLoopTest(unittest.TestCase):

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Passes through the loop: 1, start is unknown
        data = sample()
        # Expected: "Unknown intersection: I9."
        # Actual: "Unknown intersection: I9."
        result = explain_no_route(data, "I9", "I1")
        self.assertEqual(result, "Unknown intersection: I9.")

    def test_passes_all_last_unknown(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Passes through the loop: n = 2, end is unknown
        data = sample()
        # Expected: "Unknown intersection: I9."
        # Actual: "Unknown intersection: I9."
        result = explain_no_route(data, "I1", "I9")
        self.assertEqual(result, "Unknown intersection: I9.")

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Passes through the loop: n = 2, both are known (0 and n + 1 passes
        #   cannot happen)
        data = sample()
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I4")
        self.assertEqual(result, "A route is available.")


if __name__ == "__main__":
    unittest.main()
