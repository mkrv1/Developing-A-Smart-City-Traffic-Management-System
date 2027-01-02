"""White-box testing, branch testing.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the road does not exist
    [2] there is an active incident
    [3] the incident is on another road
    [4] the incident is high

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyBranchTest(unittest.TestCase):

    def test_blocked(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # New branches: 1F, 2T, 3F, 4T
        data = sample(incidents=[incident("N1", "R1", "high")])
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R1")
        self.assertIsNone(result)

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            route_penalty(data, "R8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_incident(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # New branches: 2F
        data = sample(incidents=[])
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.0)

    def test_other_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # New branches: 3T
        data = sample(incidents=[incident("N1", "R2")])
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.0)

    def test_penalty(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # New branches: 4F
        data = sample(incidents=[incident("N1", "R1", "medium")])
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)


if __name__ == "__main__":
    unittest.main()
