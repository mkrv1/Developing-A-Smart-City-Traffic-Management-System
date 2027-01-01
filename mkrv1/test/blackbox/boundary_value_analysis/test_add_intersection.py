"""Black-box testing, boundary value analysis.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

Range: length of the ID and of the name, valid range 1 or more (a = 1, no upper
limit).
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionBoundaryValueAnalysisTest(unittest.TestCase):

    def test_id_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: ID just below a: 0 characters
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, "", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_id_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: ID at a: 1 character
        data = sample()
        # Expected: result["id"] is "X"
        # Actual: result["id"] is "X"
        result = add_intersection(data, "X", "Library")
        self.assertEqual(result["id"], "X")

    def test_id_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: ID just above a: 2 characters
        data = sample()
        # Expected: result["id"] is "I6"
        # Actual: result["id"] is "I6"
        result = add_intersection(data, "I6", "Library")
        self.assertEqual(result["id"], "I6")

    def test_name_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: name just below a: 0 characters
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_name_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: name at a: 1 character
        data = sample()
        # Expected: result["name"] is "L"
        # Actual: result["name"] is "L"
        result = add_intersection(data, "I6", "L")
        self.assertEqual(result["name"], "L")

    def test_name_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: name just above a: 2 characters
        data = sample()
        # Expected: result["name"] is "Li"
        # Actual: result["name"] is "Li"
        result = add_intersection(data, "I6", "Li")
        self.assertEqual(result["name"], "Li")

    def test_name_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Boundary value: a long name: 100 characters
        data = sample()
        # Expected: len(result["name"]) is 100
        # Actual: len(result["name"]) is 100
        result = add_intersection(data, "I6", "L" * 100)
        self.assertEqual(len(result["name"]), 100)


if __name__ == "__main__":
    unittest.main()
