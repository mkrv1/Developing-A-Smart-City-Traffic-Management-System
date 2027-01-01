"""White-box testing, loop testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

Loop under test: for road in roads, n roads.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Passes through the loop: 0
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Passes through the loop: 1
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Passes through the loop: 2
        data = sample(roads=[road("R1"), road("R2")], traffic=[record("R1")])
        # Expected: ["R2"]
        # Actual: ["R2"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R2"])

    def test_passes_many(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Passes through the loop: n = 7
        data = sample()
        # Expected: ["R6", "R7"]
        # Actual: ["R6", "R7"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R6", "R7"])


if __name__ == "__main__":
    unittest.main()
