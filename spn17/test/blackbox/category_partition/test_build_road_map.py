"""Black-box testing, category partition.

Function: traffic_app.routes.build_road_map
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/build_road_map. TSLgenerator turned it into the 5
test frames in tsl/build_road_map.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.routes import build_road_map


class BuildRoadMapCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Test frame: 1 <single> Intersections = none
        data = sample(intersections=[])
        # Expected: {}
        # Actual: {}
        result = build_road_map(data)
        self.assertEqual(result, {})

    def test_frame_2_one_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Test frame: 2 <single> Road ends = one unknown
        data = sample(
            intersections=[{"id": "I1", "name": "A"}], roads=[road("R1")]
        )
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})

    def test_frame_3_some_no_roads(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Test frame: 3 Intersections = some, Roads = no roads
        data = sample(intersections=[{"id": "I1", "name": "A"}], roads=[])
        # Expected: {"I1": []}
        # Actual: {"I1": []}
        result = build_road_map(data)
        self.assertEqual(result, {"I1": []})

    def test_frame_4_some_one_road_both_known(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Test frame: 4 Intersections = some, Roads = one road, Road ends =
        #   both known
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

    def test_frame_5_some_two_between_the_same_places_both_known(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.routes.build_road_map
        # Test frame: 5 Intersections = some, Roads = two between the same
        #   places, Road ends = both known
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


if __name__ == "__main__":
    unittest.main()
