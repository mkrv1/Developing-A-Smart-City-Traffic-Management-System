"""White-box testing, branch testing.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the incident does not exist
    [2] the incident is resolved
    [3] the road's latest traffic is high
    [4] another active incident is on the road
    [5] score == 1
    [6] score == 2
    [7] score == 3

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F, 7T, 7F.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityBranchTest(unittest.TestCase):

    def test_high(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # New branches: 1F, 2F, 3F, 4F, 5F, 6F, 7T
        data = sample(traffic=[], incidents=[incident("N1", severity="high")])
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_medium_both(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # New branches: 3T, 4T, 7F
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1", severity="medium"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")

    def test_missing(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            incident_priority(data, "N8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_resolved(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # New branches: 2T
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "none")

    def test_low(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # New branches: 5T
        data = sample(traffic=[], incidents=[incident("N1")])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")

    def test_medium(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # New branches: 6T
        data = sample(
            traffic=[], incidents=[incident("N1", severity="medium")]
        )
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")


if __name__ == "__main__":
    unittest.main()
