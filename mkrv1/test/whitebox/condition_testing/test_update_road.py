"""White-box testing, condition testing.

Function: traffic_app.roads.update_road
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] road is None
    a=T: test_no_road
    a=F: test_invalid_result

Condition 2:
    [a] isinstance(changes, dict)
    [b] changes
    a=T b=T: test_invalid_result
    a=T b=F: test_empty_changes
    a=F b=T: test_changes_not_dict
    a=F b=F: test_bad_changes

Condition 3:
    [a] "id" in changes
    a=T: test_has_id
    a=F: test_invalid_result

Condition 4:
    [a] field not in UPDATABLE_FIELDS
    a=T: test_unknown
    a=F: test_invalid_result

Condition 5:
    [a] unknown
    a=T: test_unknown
    a=F: test_invalid_result

Condition 6:
    [a] other["id"] != road_id
    a=T: test_invalid_result
    a=F: test_invalid_result
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import update_road


class UpdateRoadConditionTest(unittest.TestCase):

    def test_invalid_result(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 1: a=F; 2: a=T b=T; 3: a=F; 4: a=F; 5: a=F; 6: a=F; 6:
        #   a=T
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            update_road(data, "R2", {"end": "I2"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 4: a=T; 5: a=T
        data = sample()
        # Expected: ValueError containing "Unknown road field: lanes"
        # Actual: ValueError: Unknown road field: lanes.
        with self.assertRaisesRegex(ValueError, "Unknown road field: lanes"):
            update_road(data, "R2", {"lanes": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 1: a=T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_road(data, "R8", {"distance": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_changes(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 2: a=F b=F
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R2", None)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_has_id(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 3: a=T
        data = sample()
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            update_road(data, "R2", {"id": "R2"})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_changes(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 2: a=T b=F
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", {})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_changes_not_dict(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Conditions: 2: a=F b=T
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", "name")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
