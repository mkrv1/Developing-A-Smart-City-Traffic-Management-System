"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.list_roads
Tool: unittest, coverage.py

Range: number of stored roads, valid range 0 or more (a = 0, no upper limit).
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import list_roads


class ListRoadsBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Boundary value: a itself: 0 roads
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = list_roads(data)
        self.assertEqual(result, [])

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Boundary value: just above a: 1 road
        data = sample(roads=[road("R1")])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = list_roads(data)
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.list_roads
        # Boundary value: a value inside the range: 4 roads
        data = sample(roads=[road("R4"), road("R2"), road("R3"), road("R1")])
        # Expected: IDs ["R1", "R2", "R3", "R4"]
        # Actual: IDs ["R1", "R2", "R3", "R4"]
        result = list_roads(data)
        self.assertEqual(
            [item["id"] for item in result], ["R1", "R2", "R3", "R4"]
        )


if __name__ == "__main__":
    unittest.main()
