"""White-box testing, loop testing.

Function: traffic_app.incidents.route_penalty
Tool: unittest, coverage.py

Loop under test: for incident in list_active_incidents(data), n active
incidents; it stops at a high one.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import route_penalty


class RoutePenaltyLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: 0.0
        # Actual: 0.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.0)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Passes through the loop: 1
        data = sample(incidents=[incident("N1")])
        # Expected: 0.5
        # Actual: 0.5
        result = route_penalty(data, "R1")
        self.assertEqual(result, 0.5)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Passes through the loop: 2
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: 1.0
        # Actual: 1.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 1.0)

    def test_passes_stopped_early(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Passes through the loop: m = 2 of n = 3, the second is high
        data = sample(
            incidents=[
                incident("N1"),
                incident("N2", severity="high"),
                incident("N3"),
            ]
        )
        # Expected: None
        # Actual: None
        result = route_penalty(data, "R1")
        self.assertIsNone(result)

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.route_penalty
        # Passes through the loop: n = 3
        data = sample(
            incidents=[
                incident("N1"),
                incident("N2"),
                incident("N3", severity="medium"),
            ]
        )
        # Expected: 2.0
        # Actual: 2.0
        result = route_penalty(data, "R1")
        self.assertEqual(result, 2.0)


if __name__ == "__main__":
    unittest.main()
