"""Black-box testing, category partition.

Function: traffic_app.roads.add_road
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/add_road. TSLgenerator turned it into the 9 test
frames in tsl/add_road.tsl. Each test below is one of those frames with real
values.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_road


class AddRoadCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_already_used(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 1 <error> Road ID = already used
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_road(data, "R1", "Copy", "I1", "I4", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 2 <error> Road ID = blank
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_road(data, " ", "New Road", "I1", "I4", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_empty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 3 <error> Name = empty
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_road(data, "R8", "", "I1", "I4", 1.5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_zero(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 4 <error> Distance = zero
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            add_road(data, "R8", "Zero", "I1", "I4", 0)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_over_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 5 <error> Distance = over maximum
        data = sample()
        # Expected: ValueError containing "at most 100"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "at most 100"):
            add_road(data, "R8", "Too Long", "I1", "I4", 100.1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_same(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 6 <error> Ends = same
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            add_road(data, "R8", "Loop", "I1", "I1", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_7_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 7 <error> Ends = unknown
        data = sample()
        # Expected: ValueError containing "I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "I9 does not exist"):
            add_road(data, "R8", "Nowhere", "I1", "I9", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_8_new_text_normal_different(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 8 Road ID = new, Name = text, Distance = normal, Ends =
        #   different
        data = sample()
        # Expected: result["distance"] is 1.5
        # Actual: result["distance"] is 1.5
        result = add_road(data, "R8", "New Road", "I1", "I4", 1.5)
        self.assertEqual(result["distance"], 1.5)
        self.assertEqual(data["roads"][-1], result)

    def test_frame_9_new_text_maximum_different(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Test frame: 9 Road ID = new, Name = text, Distance = maximum, Ends =
        #   different
        data = sample()
        # Expected: result["id"] is "R8"
        # Actual: result["id"] is "R8"
        result = add_road(data, "R8", "Long Road", "I1", "I4", 100)
        self.assertEqual(result["id"], "R8")
        self.assertEqual(len(data["roads"]), 8)


if __name__ == "__main__":
    unittest.main()
