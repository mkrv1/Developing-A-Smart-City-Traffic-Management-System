"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.list_incidents
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Incidents: none / one / many.
    Stored order: sorted / unsorted.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_incidents


class ListIncidentsEquivalencePartitioningTest(unittest.TestCase):

    def test_no_incidents(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Class: valid, none
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_incidents(data)
        self.assertEqual(result, [])

    def test_one_incident(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Class: valid, one
        data = sample(incidents=[incident("N1")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_unsorted(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Class: valid, many, unsorted
        data = sample(
            incidents=[incident("N2"), incident("N3"), incident("N1")]
        )
        # Expected: IDs ["N1", "N2", "N3"]
        # Actual: IDs ["N1", "N2", "N3"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2", "N3"])

    def test_includes_resolved(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Class: valid, many, one resolved
        data = sample()
        # Expected: IDs ["N1", "N2", "N3", "N4"]
        # Actual: IDs ["N1", "N2", "N3", "N4"]
        result = list_incidents(data)
        self.assertEqual(
            [item["id"] for item in result], ["N1", "N2", "N3", "N4"]
        )


if __name__ == "__main__":
    unittest.main()
