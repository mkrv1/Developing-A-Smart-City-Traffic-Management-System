"""White-box testing, branch testing.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] there is a road
    [2] the road has no record

Branches to cover: 1T, 1F, 2T, 2F.
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficBranchTest(unittest.TestCase):

    def test_without_record(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # New branches: 1T, 2T
        data = sample(roads=[road("R1")], traffic=[])
        # Expected: ["R1"]
        # Actual: ["R1"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1"])

    def test_no_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # New branches: 1F
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_with_record(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # New branches: 2F
        data = sample(roads=[road("R1")], traffic=[record("R1")])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
