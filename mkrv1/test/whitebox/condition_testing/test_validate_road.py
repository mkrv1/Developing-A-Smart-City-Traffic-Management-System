"""White-box testing, condition testing.

Function: traffic_app.roads.validate_road
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] isinstance(road, dict)
    a=T: test_no_end
    a=F: test_not_dict

Condition 2:
    [a] field not in road
    a=T: test_missing_field
    a=F: test_no_end

Condition 3:
    [a] missing
    a=T: test_missing_field
    a=F: test_no_end

Condition 4:
    [a] _is_text(road["id"])
    a=T: test_no_end
    a=F: test_bad_id

Condition 5:
    [a] _is_text(road["name"])
    a=T: test_no_end
    a=F: test_bad_name

Condition 6:
    [a] _is_number(road["distance"])
    a=T: test_no_end
    a=F: test_distance_type

Condition 7:
    [a] 0 < road["distance"]
    [b] road["distance"] <= MAX_DISTANCE_KM
    a=T b=T: test_no_end
    a=T b=F: test_distance_over
    a=F b=T: test_distance_range
    a=F b=F: impossible, a distance cannot be 0 or less and also over 100

Condition 8:
    [a] road["start"] == road["end"]
    a=T: test_same_ends
    a=F: test_no_end

Condition 9:
    [a] _intersection_exists(data, road[key])
    a=T: test_no_end
    a=F: test_no_end

Condition 10:
    [a] any((other["id"] == road["id"] for other in data.get("roads", [])))
    a=T: test_duplicate
    a=F: test_valid

Condition 11 (in _is_number):
    [a] isinstance(value, (int, float))
    [b] isinstance(value, bool)
    a=T b=T: test_distance_bool
    a=T b=F: test_no_end
    a=F b=T: impossible, every bool is also an int in Python
    a=F b=F: test_distance_type
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import validate_road


class ValidateRoadConditionTest(unittest.TestCase):

    def test_no_end(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 1: a=T; 2: a=F; 3: a=F; 4: a=T; 5: a=T; 6: a=T; 7: a=T
        #   b=T; 8: a=F; 9: a=F; 9: a=T; 11: a=T b=F
        data = sample()
        # Expected: ValueError containing "Y does not exist"
        # Actual: ValueError: Intersection Y does not exist.
        with self.assertRaisesRegex(ValueError, "Y does not exist"):
            validate_road(data, road("R8", "I3", "Y"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing_field(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 2: a=T; 3: a=T
        data = sample()
        # Expected: ValueError containing "missing: name, start, end, distance"
        # Actual: ValueError: Road is missing: name, start, end, distance.
        with self.assertRaisesRegex(
            ValueError, "missing: name, start, end, distance"
        ):
            validate_road(data, {"id": "R8"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_type(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 6: a=F; 11: a=F b=F
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=None))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 1: a=F
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_road(data, None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_id(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 4: a=F
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            validate_road(data, road(""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_name(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 5: a=F
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            validate_road(data, dict(road("R8"), name=""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_range(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 7: a=F b=T
        data = sample()
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            validate_road(data, road("R8", distance=0))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_ends(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 8: a=T
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            validate_road(data, road("R8", "I3", "I3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_duplicate(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 10: a=T
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R7 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_road(data, road("R7", "I3", "I5"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_valid(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 10: a=F
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_road(data, road("R8", "I3", "I5"))
        self.assertTrue(result)

    def test_distance_over(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 7: a=T b=F
        data = sample()
        # Expected: ValueError containing "at most 100"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "at most 100"):
            validate_road(data, road("R8", distance=100.01))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_distance_bool(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Conditions: 11: a=T b=T
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            validate_road(data, road("R8", distance=True))
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
