"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.find_roads_without_traffic
Tool: unittest, coverage.py

Range: roads without a record out of 2 (a = 0, b = 2).
"""

import unittest

from testing_helpers import record, road, sample
from traffic_app.traffic import find_roads_without_traffic


class FindRoadsWithoutTrafficBoundaryValueAnalysisTest(unittest.TestCase):

    def test_zero_roads(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Boundary value: no roads at all
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Boundary value: a itself: 0 of 2
        data = sample(roads=[road("R1"), road("R2")])
        # Expected: []
        # Actual: []
        result = find_roads_without_traffic(data)
        self.assertEqual(result, [])

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Boundary value: between a and b: 1 of 2
        data = sample(roads=[road("R1"), road("R2")], traffic=[record("R1")])
        # Expected: ["R2"]
        # Actual: ["R2"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R2"])

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.find_roads_without_traffic
        # Boundary value: b itself: 2 of 2
        data = sample(roads=[road("R1"), road("R2")], traffic=[])
        # Expected: ["R1", "R2"]
        # Actual: ["R1", "R2"]
        result = find_roads_without_traffic(data)
        self.assertEqual(result, ["R1", "R2"])


if __name__ == "__main__":
    unittest.main()
