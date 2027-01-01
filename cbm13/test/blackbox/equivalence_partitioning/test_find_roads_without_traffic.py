"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Roads: none / some.
    Roads without records: none / some / all.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficEquivalencePartitioningTest(unittest.TestCase):

    def test_some_without(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Class: valid, some roads without records
        data = sample()
        # Expected: ["R6", "R7"]
        # Actual: ["R6", "R7"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R6", "R7"])

    def test_all_without(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Class: valid, all roads without records, unsorted
        data = sample(roads=[road("R2"), road("R1")], traffic=[])
        # Expected: ["R1", "R2"]
        # Actual: ["R1", "R2"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1", "R2"])

    def test_none_without(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Class: valid, every road has a record
        data = sample(roads=[road("R1")])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_no_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Class: valid, no roads
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
