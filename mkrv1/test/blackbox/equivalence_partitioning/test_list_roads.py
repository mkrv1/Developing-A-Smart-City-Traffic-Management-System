"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.list_roads
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Number of roads: none / one / many.
    Stored order: sorted / unsorted.
    Roads list: present / missing.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import list_roads


class ListRoadsEquivalencePartitioningTest(unittest.TestCase):

    def test_no_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Class: valid, none
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = list_roads(data)
        self.assertEqual(result, [])

    def test_one_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Class: valid, one
        data = sample(roads=[road("R1")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_unsorted_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Class: valid, many, unsorted
        data = sample(roads=[road("R3"), road("R1"), road("R2")])
        # Expected: IDs ["R1", "R2", "R3"]
        # Actual: IDs ["R1", "R2", "R3"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1", "R2", "R3"])
        self.assertEqual(data["roads"][0]["id"], "R3")

    def test_sample_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Class: valid, many, sorted
        data = sample()
        # Expected: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        # Actual: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        result = list_roads(data)
        self.assertEqual(
            [item["id"] for item in result],
            ["R1", "R2", "R3", "R4", "R5", "R6", "R7"],
        )


if __name__ == "__main__":
    unittest.main()
