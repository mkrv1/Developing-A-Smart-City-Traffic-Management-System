"""White-box testing, condition testing.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] incident["active"]
    a=T: test_sample_data
    a=F: test_sample_data
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import incident_summary


class IncidentSummaryConditionTest(unittest.TestCase):

    def test_sample_data(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Conditions: 1: a=F; 1: a=T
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


if __name__ == "__main__":
    unittest.main()
