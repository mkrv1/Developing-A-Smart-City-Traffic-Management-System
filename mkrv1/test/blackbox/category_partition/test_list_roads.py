"""Black-box testing, category partition.

Function: traffic_app.roads.list_roads
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/list_roads. TSLgenerator turned it into the 4
test frames in tsl/list_roads.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import list_roads


class ListRoadsCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Test frame: 1 <single> Number of roads = none
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = list_roads(data)
        self.assertEqual(result, [])

    def test_frame_2_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Test frame: 2 <single> Number of roads = one
        data = sample(roads=[road("R1")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_frame_3_many_sorted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Test frame: 3 Number of roads = many, Stored order = sorted
        data = sample()
        # Expected: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        # Actual: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        result = list_roads(data)
        self.assertEqual(
            [item["id"] for item in result],
            ["R1", "R2", "R3", "R4", "R5", "R6", "R7"],
        )

    def test_frame_4_many_unsorted(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Test frame: 4 Number of roads = many, Stored order = unsorted
        data = sample(roads=[road("R3"), road("R1"), road("R2")])
        # Expected: IDs ["R1", "R2", "R3"]
        # Actual: IDs ["R1", "R2", "R3"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1", "R2", "R3"])
        self.assertEqual(data["roads"][0]["id"], "R3")


if __name__ == "__main__":
    unittest.main()
