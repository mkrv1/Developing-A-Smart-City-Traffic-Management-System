"""White-box testing, condition testing.

Function: traffic_app.incidents.list_active_incidents
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] incident["active"]
    a=T: test_some_active
    a=F: test_some_active
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import list_active_incidents


class ListActiveIncidentsConditionTest(unittest.TestCase):

    def test_some_active(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Conditions: 1: a=F; 1: a=T
        data = sample()
        # Expected: IDs ["N1", "N2", "N4"]
        # Actual: IDs ["N1", "N2", "N4"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2", "N4"])


if __name__ == "__main__":
    unittest.main()
