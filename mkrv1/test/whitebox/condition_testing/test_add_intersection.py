"""White-box testing, condition testing.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] _is_text(intersection_id)
    a=T: test_invalid_name
    a=F: test_invalid_id

Condition 2:
    [a] _is_text(name)
    a=T: test_duplicate
    a=F: test_invalid_name

Condition 3:
    [a] _intersection_exists(data, intersection_id)
    a=T: test_duplicate
    a=F: test_added

Condition 4 (in _is_text):
    [a] isinstance(value, str)
    [b] value.strip() != ""
    a=T b=T: test_invalid_name
    a=T b=F: test_invalid_name
    a=F b=T: impossible, the value is not text, so strip() cannot be called
    a=F b=F: impossible, the value is not text, so strip() cannot be called
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionConditionTest(unittest.TestCase):

    def test_invalid_name(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Conditions: 1: a=T; 2: a=F; 4: a=T b=F; 4: a=T b=T
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_duplicate(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Conditions: 2: a=T; 3: a=T
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I5 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I5", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_id(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Conditions: 1: a=F
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, " ", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_added(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Conditions: 3: a=F
        data = sample()
        # Expected: {"id": "I6", "name": "Park"}
        # Actual: {"id": "I6", "name": "Park"}
        result = add_intersection(data, "I6", "Park")
        self.assertEqual(result, {"id": "I6", "name": "Park"})
        self.assertEqual(data["intersections"][-1], result)


if __name__ == "__main__":
    unittest.main()
