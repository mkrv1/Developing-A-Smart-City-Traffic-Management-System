"""White-box testing, loop testing.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

Loop under test: the pass over the n active incidents that finds others on the
same road.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Passes through the loop: 0, the incident is resolved so the loop is
        #   not reached
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "none")

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Passes through the loop: 1
        data = sample(traffic=[], incidents=[incident("N1")])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Passes through the loop: 2
        data = sample(traffic=[], incidents=[incident("N1"), incident("N2")])
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_passes_three(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Passes through the loop: n = 3, two others still add only 1
        data = sample(
            traffic=[],
            incidents=[incident("N1"), incident("N2"), incident("N3")],
        )
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")


if __name__ == "__main__":
    unittest.main()
