"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.list_active_incidents
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Incidents: none / some.
    Active: none / some / all.
    Stored order: sorted / unsorted.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_active_incidents


class ListActiveIncidentsEquivalencePartitioningTest(unittest.TestCase):

    def test_some_active(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Class: valid, some active
        data = sample()
        # Expected: IDs ["N1", "N2", "N4"]
        # Actual: IDs ["N1", "N2", "N4"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2", "N4"])

    def test_none_active(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Class: valid, none active
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])

    def test_all_active(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Class: valid, all active, unsorted
        data = sample(incidents=[incident("N2"), incident("N1")])
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])

    def test_no_incidents(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Class: valid, no incidents
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
