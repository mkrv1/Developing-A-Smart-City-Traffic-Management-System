"""Black-box testing, category partition.

Function: traffic_app.incidents.list_incidents
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/list_incidents. TSLgenerator turned it into the 4
test frames in tsl/list_incidents.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_incidents


class ListIncidentsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Test frame: 1 <single> Number of incidents = none
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_incidents(data)
        self.assertEqual(result, [])

    def test_frame_2_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Test frame: 2 <single> Number of incidents = one
        data = sample(incidents=[incident("N1")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_frame_3_many_sorted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Test frame: 3 Number of incidents = many, Stored order = sorted
        data = sample()
        # Expected: IDs ["N1", "N2", "N3", "N4"]
        # Actual: IDs ["N1", "N2", "N3", "N4"]
        result = list_incidents(data)
        self.assertEqual(
            [item["id"] for item in result], ["N1", "N2", "N3", "N4"]
        )

    def test_frame_4_many_unsorted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Test frame: 4 Number of incidents = many, Stored order = unsorted
        data = sample(
            incidents=[incident("N2"), incident("N3"), incident("N1")]
        )
        # Expected: IDs ["N1", "N2", "N3"]
        # Actual: IDs ["N1", "N2", "N3"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1", "N2", "N3"])


if __name__ == "__main__":
    unittest.main()
