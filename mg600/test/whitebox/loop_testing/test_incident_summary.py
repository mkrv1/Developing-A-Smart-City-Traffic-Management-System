"""White-box testing, loop testing.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

Loop under test: for incident in incidents, n incidents.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


class IncidentSummaryLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: result["total"] is 0
        # Actual: result["total"] is 0
        result = incident_summary(data)
        self.assertEqual(result["total"], 0)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Passes through the loop: 1
        data = sample(incidents=[incident("N1")])
        # Expected: result["active"] is 1
        # Actual: result["active"] is 1
        result = incident_summary(data)
        self.assertEqual(result["active"], 1)

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Passes through the loop: 2
        data = sample(incidents=[incident("N1"), incident("N2", "R2")])
        # Expected: result["roads_affected"] is ["R1", "R2"]
        # Actual: result["roads_affected"] is ["R1", "R2"]
        result = incident_summary(data)
        self.assertEqual(result["roads_affected"], ["R1", "R2"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Passes through the loop: n = 4
        data = sample()
        # Expected: result["total"] is 4
        # Actual: result["total"] is 4
        result = incident_summary(data)
        self.assertEqual(result["total"], 4)
        self.assertEqual(result["active"], 3)


if __name__ == "__main__":
    unittest.main()
