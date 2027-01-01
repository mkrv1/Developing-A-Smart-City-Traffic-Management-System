"""White-box testing, loop testing.

Function: traffic_app.roads.list_roads
Tool: unittest, coverage.py

Loop under test: the pass over the n roads made by sorted().
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import list_roads


class ListRoadsLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = list_roads(data)
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Passes through the loop: 1
        data = sample(roads=[road("R1")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Passes through the loop: 2
        data = sample(roads=[road("R2"), road("R1")])
        # Expected: IDs ["R1", "R2"]
        # Actual: IDs ["R1", "R2"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1", "R2"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Passes through the loop: n = 7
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
