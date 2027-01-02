"""White-box testing, branch testing.

Function: traffic_app.incidents.list_active_incidents
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] there is an incident
    [2] the incident is active

Branches to cover: 1T, 1F, 2T, 2F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_active_incidents


class ListActiveIncidentsBranchTest(unittest.TestCase):

    def test_active(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # New branches: 1T, 2T
        data = sample(incidents=[incident("N1")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_no_incidents(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # New branches: 1F
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])

    def test_not_active(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # New branches: 2F
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
