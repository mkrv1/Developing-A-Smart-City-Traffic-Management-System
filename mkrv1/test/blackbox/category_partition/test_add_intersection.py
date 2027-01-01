"""Black-box testing, category partition.

Function: traffic_app.roads.add_intersection
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/add_intersection. TSLgenerator turned it into the
7 test frames in tsl/add_intersection.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_already_used(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 1 <error> Intersection ID = already used
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I1", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 2 <error> Intersection ID = blank
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, "", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_id_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 3 <error> Intersection ID = ID not text
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, 6, "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_empty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 4 <error> Name = empty
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", " ")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_name_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 5 <error> Name = name not text
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_new_text_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 6 Intersection ID = new, Name = text, Stored
        #   intersections = none
        data = sample(intersections=[])
        # Expected: {"id": "I1", "name": "Station"}
        # Actual: {"id": "I1", "name": "Station"}
        result = add_intersection(data, "I1", "Station")
        self.assertEqual(result, {"id": "I1", "name": "Station"})

    def test_frame_7_new_text_some(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Test frame: 7 Intersection ID = new, Name = text, Stored
        #   intersections = some
        data = sample()
        # Expected: {"id": "I6", "name": "Library"}
        # Actual: {"id": "I6", "name": "Library"}
        result = add_intersection(data, "I6", "Library")
        self.assertEqual(result, {"id": "I6", "name": "Library"})
        self.assertEqual(len(data["intersections"]), 6)


if __name__ == "__main__":
    unittest.main()
