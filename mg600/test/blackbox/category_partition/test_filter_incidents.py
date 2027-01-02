"""Black-box testing, category partition.

Function: traffic_app.incidents.filter_incidents
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/filter_incidents. TSLgenerator turned it into the
7 test frames in tsl/filter_incidents.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import filter_incidents


class FilterIncidentsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_invalid(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 1 <error> Severity = invalid
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            filter_incidents(data, severity="huge")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_any_road_any_severity(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 2 Road = any road, Severity = any severity
        data = sample()
        # Expected: IDs ["N1", "N2", "N3", "N4"]
        # Actual: IDs ["N1", "N2", "N3", "N4"]
        result = filter_incidents(data)
        self.assertEqual(
            [item["id"] for item in result], ["N1", "N2", "N3", "N4"]
        )

    def test_frame_3_any_road_matching(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 3 Road = any road, Severity = matching
        data = sample()
        # Expected: IDs ["N3", "N4"]
        # Actual: IDs ["N3", "N4"]
        result = filter_incidents(data, severity="low")
        self.assertEqual([item["id"] for item in result], ["N3", "N4"])

    def test_frame_4_with_incidents_any_severity(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 4 Road = with incidents, Severity = any severity
        data = sample()
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = filter_incidents(data, "R1")
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_frame_5_with_incidents_matching(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 5 Road = with incidents, Severity = matching
        data = sample()
        # Expected: IDs ["N4"]
        # Actual: IDs ["N4"]
        result = filter_incidents(data, "R6", "low")
        self.assertEqual([item["id"] for item in result], ["N4"])

    def test_frame_6_without_incidents_any_severity(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 6 Road = without incidents, Severity = any severity
        data = sample()
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R7")
        self.assertEqual(result, [])

    def test_frame_7_without_incidents_matching(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Test frame: 7 Road = without incidents, Severity = matching
        data = sample()
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R7", "low")
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
