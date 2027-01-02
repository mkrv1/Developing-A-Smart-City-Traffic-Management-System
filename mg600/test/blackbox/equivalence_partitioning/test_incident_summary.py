"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Incidents: none / some.
    State: active / resolved.
    Roads affected: none / one shared by several / several.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


class IncidentSummaryEquivalencePartitioningTest(unittest.TestCase):

    def test_sample_data(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Class: valid, some active, some resolved
        data = sample()
        # Expected: {"total": 4, "active": 3, "resolved": 1,
        #   "active_by_severity": {"low": 1, "medium": 1, "high": 1},
        #   "roads_affected": ["R1", "R4", "R6"]}
        # Actual: {"total": 4, "active": 3, "resolved": 1,
        #   "active_by_severity": {"low": 1, "medium": 1, "high": 1},
        #   "roads_affected": ["R1", "R4", "R6"]}
        result = incident_summary(data)
        self.assertEqual(
            result,
            {
                "total": 4,
                "active": 3,
                "resolved": 1,
                "active_by_severity": {"low": 1, "medium": 1, "high": 1},
                "roads_affected": ["R1", "R4", "R6"],
            },
        )

    def test_no_incidents(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Class: valid, none
        data = sample(incidents=[])
        # Expected: {"total": 0, "active": 0, "resolved": 0,
        #   "active_by_severity": {"low": 0, "medium": 0, "high": 0},
        #   "roads_affected": []}
        # Actual: {"total": 0, "active": 0, "resolved": 0,
        #   "active_by_severity": {"low": 0, "medium": 0, "high": 0},
        #   "roads_affected": []}
        result = incident_summary(data)
        self.assertEqual(
            result,
            {
                "total": 0,
                "active": 0,
                "resolved": 0,
                "active_by_severity": {"low": 0, "medium": 0, "high": 0},
                "roads_affected": [],
            },
        )

    def test_shared_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Class: valid, two active on one road
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: result["roads_affected"] is ["R1"]
        # Actual: result["roads_affected"] is ["R1"]
        result = incident_summary(data)
        self.assertEqual(result["roads_affected"], ["R1"])
        self.assertEqual(result["active"], 2)

    def test_all_resolved(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Class: valid, all resolved
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: result["resolved"] is 1
        # Actual: result["resolved"] is 1
        result = incident_summary(data)
        self.assertEqual(result["resolved"], 1)
        self.assertEqual(result["roads_affected"], [])


if __name__ == "__main__":
    unittest.main()
