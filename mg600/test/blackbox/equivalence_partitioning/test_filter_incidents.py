"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.filter_incidents
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: not given / with incidents / without incidents.
    Severity: not given / valid / invalid.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import filter_incidents


class FilterIncidentsEquivalencePartitioningTest(unittest.TestCase):

    def test_no_filters(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: valid, nothing given
        data = sample()
        # Expected: IDs ["N1", "N2", "N3", "N4"]
        # Actual: IDs ["N1", "N2", "N3", "N4"]
        result = filter_incidents(data)
        self.assertEqual(
            [item["id"] for item in result], ["N1", "N2", "N3", "N4"]
        )

    def test_by_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: valid, road with incidents
        data = sample()
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = filter_incidents(data, "R1")
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_by_severity(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: valid, severity valid
        data = sample()
        # Expected: IDs ["N3", "N4"]
        # Actual: IDs ["N3", "N4"]
        result = filter_incidents(data, severity="low")
        self.assertEqual([item["id"] for item in result], ["N3", "N4"])

    def test_both_match(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: valid, both given, both match
        data = sample()
        # Expected: IDs ["N4"]
        # Actual: IDs ["N4"]
        result = filter_incidents(data, "R6", "low")
        self.assertEqual([item["id"] for item in result], ["N4"])

    def test_one_matches(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: valid, both given, only the road matches
        data = sample()
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R6", "high")
        self.assertEqual(result, [])

    def test_road_without(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: valid, road without incidents
        data = sample()
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R7")
        self.assertEqual(result, [])

    def test_invalid_severity(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Class: invalid, severity invalid
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            filter_incidents(data, severity="huge")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
