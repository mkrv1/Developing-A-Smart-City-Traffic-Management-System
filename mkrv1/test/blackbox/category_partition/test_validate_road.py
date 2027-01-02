"""Black-box testing, category partition.

Function: traffic_app.roads.validate_road
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/validate_road. TSLgenerator turned it into the 10
test frames in tsl/validate_road.tsl. Each test below is one of those frames
with real values.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import validate_road


class ValidateRoadCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_not_a_dict(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 1 <error> Record = not a dict
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_road(data, ["R8"])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_field_missing(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 2 <error> Record = field missing
        data = sample()
        # Expected: ValueError containing "missing: end, distance"
        # Actual: ValueError: Road is missing: end, distance.
        with self.assertRaisesRegex(ValueError, "missing: end, distance"):
            validate_road(data, {"id": "R8", "name": "New", "start": "I1"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_already_used(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 3 <error> Road ID = already used
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R1"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_over_maximum(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 4 <error> Distance = over maximum
        data = sample()
        # Expected: ValueError containing "at most 100"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "at most 100"):
            validate_road(data, road("R8", distance=100.01))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_negative(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 5 <error> Distance = negative
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=-1))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 6 <error> Distance = text
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance="5"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_7_true_or_false(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 7 <error> Distance = True or False
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=True))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_8_unknown(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 8 <error> Start = unknown
        data = sample()
        # Expected: ValueError containing "I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "I9 does not exist"):
            validate_road(data, road("R8", start="I9"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_9_complete_new_normal_known(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 9 Record = complete, Road ID = new, Distance = normal,
        #   Start = known
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8"))
        self.assertTrue(result)

    def test_frame_10_complete_new_maximum_known(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Test frame: 10 Record = complete, Road ID = new, Distance = maximum,
        #   Start = known
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8", distance=100))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
