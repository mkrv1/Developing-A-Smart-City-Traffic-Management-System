"""Black-box testing, category partition.

Function: traffic_app.roads.find_road
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/find_road. TSLgenerator turned it into the 7 test
frames in tsl/find_road.tsl. Each test below is one of those frames with real
values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import find_road


class FindRoadCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 1 <error> Road ID = blank
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 2 <error> Road ID = not text
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 3 <single> Number of roads = none
        data = sample(roads=[])
        # Expected: None
        # Actual: None
        result = find_road(data, "R1")
        self.assertIsNone(result)

    def test_frame_4_matches_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 4 Road ID = matches, Number of roads = one
        data = sample(roads=[road("R1")])
        # Expected: result["id"] is "R1"
        # Actual: result["id"] is "R1"
        result = find_road(data, "R1")
        self.assertEqual(result["id"], "R1")

    def test_frame_5_matches_many(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 5 Road ID = matches, Number of roads = many
        data = sample()
        # Expected: result["name"] is "Bypass"
        # Actual: result["name"] is "Bypass"
        result = find_road(data, "R7")
        self.assertEqual(result["name"], "Bypass")

    def test_frame_6_unknown_one(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 6 Road ID = unknown, Number of roads = one
        data = sample(roads=[road("R1")])
        # Expected: None
        # Actual: None
        result = find_road(data, "R9")
        self.assertIsNone(result)

    def test_frame_7_unknown_many(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Test frame: 7 Road ID = unknown, Number of roads = many
        data = sample()
        # Expected: None
        # Actual: None
        result = find_road(data, "R99")
        self.assertIsNone(result)


if __name__ == "__main__":
    unittest.main()
