"""Black-box testing, equivalence partitioning.

Function: traffic_app.routes.build_road_map
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Intersections: none / some.
    Roads: none / valid / with an unknown end / two between the same places.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapEquivalencePartitioningTest(unittest.TestCase):

    def test_two_way(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Class: valid, one road, listed both ways
        data = sample(
            intersections=[
                {"id": "I1", "name": "A"},
                {"id": "I2", "name": "B"},
            ],
            roads=[road("R1")],
        )
        # Expected: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        # Actual: {"I1": [("I2", "R1")], "I2": [("I1", "R1")]}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": [("I2", "R1")], "I2": [("I1", "R1")]})

    def test_no_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Class: valid, intersections, no roads
        data = sample(intersections=[{"id": "I1", "name": "A"}], roads=[])
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})

    def test_no_intersections(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Class: valid, roads whose ends are all unknown
        data = sample(intersections=[])
        # Expected: {}
        # Actual: {}
        result = build_road_map(data)
        self.assertEqual(result, {})

    def test_unknown_end(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Class: valid, one end unknown: skipped
        data = sample(
            intersections=[{"id": "I1", "name": "A"}], roads=[road("R1")]
        )
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})

    def test_parallel_roads(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Class: valid, two roads between the same places
        data = sample(
            intersections=[
                {"id": "I1", "name": "A"},
                {"id": "I2", "name": "B"},
            ],
            roads=[road("R1"), road("R2")],
        )
        # Expected: result["I1"] is [("I2", "R1"), ("I2", "R2")]
        # Actual: result["I1"] is [("I2", "R1"), ("I2", "R2")]
        result = build_road_map(data)
        self.assertEqual(result["I1"], [("I2", "R1"), ("I2", "R2")])

    def test_sample_data(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Class: valid, sample city
        data = sample()
        # Expected: result["I5"] is [("I4", "R6"), ("I1", "R7")]
        # Actual: result["I5"] is [("I4", "R6"), ("I1", "R7")]
        result = build_road_map(data)
        self.assertEqual(result["I5"], [("I4", "R6"), ("I1", "R7")])


if __name__ == "__main__":
    unittest.main()
