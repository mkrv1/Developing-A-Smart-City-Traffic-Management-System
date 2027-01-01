"""Black-box testing, category partition.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/find_roads_without_traffic. TSLgenerator turned
it into the 4 test frames in tsl/find_roads_without_traffic.tsl. Each test
below is one of those frames with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Test frame: 1 <single> Roads = none
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_frame_2_some_no_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Test frame: 2 Roads = some, Roads without a record = no road
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_frame_3_some_some_roads(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Test frame: 3 Roads = some, Roads without a record = some roads
        data = sample()
        # Expected: ["R6", "R7"]
        # Actual: ["R6", "R7"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R6", "R7"])

    def test_frame_4_some_all_roads(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Test frame: 4 Roads = some, Roads without a record = all roads
        data = sample(roads=[road("R2"), road("R1")], traffic=[])
        # Expected: ["R1", "R2"]
        # Actual: ["R1", "R2"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1", "R2"])


if __name__ == "__main__":
    unittest.main()
