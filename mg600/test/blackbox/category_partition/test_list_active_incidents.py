"""Black-box testing, category partition.

Function: traffic_app.incidents.list_active_incidents
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/list_active_incidents. TSLgenerator turned it
into the 4 test frames in tsl/list_active_incidents.tsl. Each test below is one
of those frames with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_active_incidents


class ListActiveIncidentsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Test frame: 1 <single> Incidents = none
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])

    def test_frame_2_some_no_active(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Test frame: 2 Incidents = some, Active = no active
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: []
        # Actual: []
        result = list_active_incidents(data)
        self.assertEqual(result, [])

    def test_frame_3_some_some_active(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Test frame: 3 Incidents = some, Active = some active
        data = sample()
        # Expected: IDs ["N1", "N2", "N4"]
        # Actual: IDs ["N1", "N2", "N4"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2", "N4"])

    def test_frame_4_some_all_active(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_active_incidents
        # Test frame: 4 Incidents = some, Active = all active
        data = sample(incidents=[incident("N2"), incident("N1")])
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = list_active_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])


if __name__ == "__main__":
    unittest.main()
