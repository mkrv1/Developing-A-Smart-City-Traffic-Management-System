"""Black-box testing, category partition.

Function: traffic_app.roads.connect_road
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/connect_road. TSLgenerator turned it into the 6
test frames in tsl/connect_road.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_unknown_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Test frame: 1 <error> Road = unknown road
        data = sample()
        # Expected: ValueError containing "Road R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R9 does not exist"):
            connect_road(data, "R9", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_unknown_start(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Test frame: 2 <error> Start = unknown start
        data = sample()
        # Expected: ValueError containing "Intersection I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection I9 does not exist"
        ):
            connect_road(data, "R1", "I9", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_unknown_end(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Test frame: 3 <error> End = unknown end
        data = sample()
        # Expected: ValueError containing "Intersection I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection I9 does not exist"
        ):
            connect_road(data, "R1", "I1", "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_same_as_start(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Test frame: 4 <error> End = same as start
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            connect_road(data, "R1", "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_existing_known_other_place_new_places(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Test frame: 5 Road = existing, Start = known, End = other place, Road
        #   direction = new places
        data = sample()
        # Expected: result["end"] is "I5"
        # Actual: result["end"] is "I5"
        result = connect_road(data, "R1", "I3", "I5")
        self.assertEqual(result["end"], "I5")
        self.assertEqual(data["roads"][0]["start"], "I3")

    def test_frame_6_existing_known_other_place_reversed(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Test frame: 6 Road = existing, Start = known, End = other place, Road
        #   direction = reversed
        data = sample()
        # Expected: result["start"] is "I2"
        # Actual: result["start"] is "I2"
        result = connect_road(data, "R1", "I2", "I1")
        self.assertEqual(result["start"], "I2")
        self.assertEqual(result["end"], "I1")


if __name__ == "__main__":
    unittest.main()
