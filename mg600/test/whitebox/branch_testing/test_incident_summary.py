"""White-box testing, branch testing.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] there is an incident
    [2] the incident is active

Branches to cover: 1T, 1F, 2T, 2F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


class IncidentSummaryBranchTest(unittest.TestCase):

    def test_active(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # New branches: 1T, 2T
        data = sample(incidents=[incident("N1", "R3", "high")])
        # Expected: result["active_by_severity"]["high"] is 1
        # Actual: result["active_by_severity"]["high"] is 1
        result = incident_summary(data)
        self.assertEqual(result["active_by_severity"]["high"], 1)
        self.assertEqual(result["roads_affected"], ["R3"])

    def test_no_incidents(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # New branches: 1F
        data = sample(incidents=[])
        # Expected: result["total"] is 0
        # Actual: result["total"] is 0
        result = incident_summary(data)
        self.assertEqual(result["total"], 0)

    def test_resolved(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # New branches: 2F
        data = sample(incidents=[incident("N1", "R3", active=False)])
        # Expected: result["resolved"] is 1
        # Actual: result["resolved"] is 1
        result = incident_summary(data)
        self.assertEqual(result["resolved"], 1)
        self.assertEqual(result["active"], 0)


if __name__ == "__main__":
    unittest.main()
