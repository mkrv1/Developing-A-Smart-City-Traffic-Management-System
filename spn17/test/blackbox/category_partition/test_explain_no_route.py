"""Black-box testing, category partition.

Function: traffic_app.routes.explain_no_route
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/explain_no_route. TSLgenerator turned it into the
6 test frames in tsl/explain_no_route.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import explain_no_route


class ExplainNoRouteCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown_start(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Test frame: 1 <error> Places = unknown start
        data = sample()
        # Expected: "Unknown intersection: I8."
        # Actual: "Unknown intersection: I8."
        result = explain_no_route(data, "I8", "I9")
        self.assertEqual(result, "Unknown intersection: I8.")

    def test_frame_2_unknown_end(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Test frame: 2 <error> Places = unknown end
        data = sample()
        # Expected: "Unknown intersection: I9."
        # Actual: "Unknown intersection: I9."
        result = explain_no_route(data, "I1", "I9")
        self.assertEqual(result, "Unknown intersection: I9.")

    def test_frame_3_same_place(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Test frame: 3 <error> Places = same place
        data = sample()
        # Expected: "Start and end are the same."
        # Actual: "Start and end are the same."
        result = explain_no_route(data, "I1", "I1")
        self.assertEqual(result, "Start and end are the same.")

    def test_frame_4_not_connected(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Test frame: 4 <single> Roads = not connected
        data = sample(roads=[road("R1")])
        # Expected: "No roads connect I1 and I3."
        # Actual: "No roads connect I1 and I3."
        result = explain_no_route(data, "I1", "I3")
        self.assertEqual(result, "No roads connect I1 and I3.")

    def test_frame_5_different_known_places_connected_a_route_is_open(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Test frame: 5 Places = different known places, Roads = connected,
        #   Incidents = a route is open
        data = sample()
        # Expected: "A route is available."
        # Actual: "A route is available."
        result = explain_no_route(data, "I1", "I4")
        self.assertEqual(result, "A route is available.")

    def test_frame_6_different_known_places_connected_all_routes_blocked(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.explain_no_route
        # Test frame: 6 Places = different known places, Roads = connected,
        #   Incidents = all routes blocked
        data = sample(roads=[road("R4", "I3", "I4")])
        # Expected: "All routes are blocked by incidents."
        # Actual: "All routes are blocked by incidents."
        result = explain_no_route(data, "I3", "I4")
        self.assertEqual(result, "All routes are blocked by incidents.")


if __name__ == "__main__":
    unittest.main()
