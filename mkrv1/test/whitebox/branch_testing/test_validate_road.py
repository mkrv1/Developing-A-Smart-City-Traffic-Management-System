"""White-box testing, branch testing.

Function: traffic_app.roads.validate_road
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] road is not a dict
    [2] a field is missing
    [3] the ID is not non-empty text
    [4] the name is not non-empty text
    [5] the distance is not a number
    [6] the distance is not in (0, 100]
    [7] start == end
    [8] start does not exist
    [9] end does not exist
    [10] another road has this ID

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F, 7T, 7F, 8T,
8F, 9T, 9F, 10T, 10F.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import validate_road


class ValidateRoadBranchTest(unittest.TestCase):

    def test_duplicate(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 1F, 2F, 3F, 4F, 5F, 6F, 7F, 8F, 9F, 10T
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R7 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R7", "I3", "I5"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_road(data, None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing_field(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "missing: name, start, end, distance"
        # Actual: ValueError: Road is missing: name, start, end, distance.
        with self.assertRaisesRegex(
            ValueError, "missing: name, start, end, distance"
        ):
            validate_road(data, {"id": "R8"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_id(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            validate_road(data, road(""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_name(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 4T
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            validate_road(data, dict(road("R8"), name=""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_type(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 5T
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=None))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_range(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 6T
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=0))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_ends(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 7T
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            validate_road(data, road("R8", "I3", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_start(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 8T
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            validate_road(data, road("R8", "X", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_end(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 9T
        data = sample()
        # Expected: ValueError containing "Y does not exist"
        # Actual: ValueError: Intersection Y does not exist.
        with self.assertRaisesRegex(ValueError, "Y does not exist"):
            validate_road(data, road("R8", "I3", "Y"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_valid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # New branches: 10F
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8", "I3", "I5"))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
