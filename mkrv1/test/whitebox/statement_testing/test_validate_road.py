"""White-box testing, statement testing.

Function: traffic_app.roads.validate_road
Tool: unittest, coverage.py

The function and its helpers (_is_number) have 22 statements. Together the
tests below execute all of them: 22 / 22 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import validate_road


class ValidateRoadStatementTest(unittest.TestCase):

    def test_duplicate(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 13 new, 13 of 22 covered so far (59%)
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R7 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R7", "I3", "I5"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 14 of 22 covered so far (63%)
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_road(data, None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing_field(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 15 of 22 covered so far (68%)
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
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 16 of 22 covered so far (72%)
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            validate_road(data, road(""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_name(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 17 of 22 covered so far (77%)
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            validate_road(data, dict(road("R8"), name=""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_type(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 18 of 22 covered so far (81%)
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=None))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_range(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 19 of 22 covered so far (86%)
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=0))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_ends(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 20 of 22 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            validate_road(data, road("R8", "I3", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_start(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 21 of 22 covered so far (95%)
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            validate_road(data, road("R8", "X", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_valid(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Statements: 1 new, 22 of 22 covered so far (100%)
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8", "I3", "I5"))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
