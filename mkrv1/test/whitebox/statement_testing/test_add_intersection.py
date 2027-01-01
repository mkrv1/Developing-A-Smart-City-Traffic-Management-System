"""White-box testing, statement testing.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

The function and its helpers (_is_text) have 10 statements. Together the tests
below execute all of them: 10 / 10 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionStatementTest(unittest.TestCase):

    def test_added(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Statements: 7 new, 7 of 10 covered so far (70%)
        data = sample()
        # Expected: {"id": "I6", "name": "Park"}
        # Actual: {"id": "I6", "name": "Park"}
        result = add_intersection(data, "I6", "Park")
        self.assertEqual(result, {"id": "I6", "name": "Park"})
        self.assertEqual(data["intersections"][-1], result)

    def test_invalid_id(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Statements: 1 new, 8 of 10 covered so far (80%)
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, " ", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_name(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Statements: 1 new, 9 of 10 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_duplicate(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Statements: 1 new, 10 of 10 covered so far (100%)
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I5 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I5", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
