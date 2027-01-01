"""White-box testing, loop testing.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

Loop under test: for road in list_roads(data), n roads.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import filter_roads


class FilterRoadsLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = filter_roads(data, "I1")
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Passes through the loop: 1
        data = sample(roads=[road("R1")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, "I1")
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Passes through the loop: 2
        data = sample(roads=[road("R1"), road("R2", "I2", "I3")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, "I1")
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Passes through the loop: n = 7
        data = sample()
        # Expected: IDs ["R1", "R3", "R7"]
        # Actual: IDs ["R1", "R3", "R7"]
        result = filter_roads(data, "I1")
        self.assertEqual([item["id"] for item in result], ["R1", "R3", "R7"])


if __name__ == "__main__":
    unittest.main()
