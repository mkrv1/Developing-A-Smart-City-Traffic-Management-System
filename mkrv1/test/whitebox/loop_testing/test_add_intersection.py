"""White-box testing, loop testing.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

Loop under test: inside _intersection_exists: the search for the ID in the n =
5 intersections.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Passes through the loop: 0
        data = sample(intersections=[])
        # Expected: len(data["intersections"]) is 1
        # Actual: len(data["intersections"]) is 1
        add_intersection(data, "I1", "Library")
        self.assertEqual(len(data["intersections"]), 1)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Passes through the loop: 1
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I1", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Passes through the loop: 2
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I2 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I2", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Passes through the loop: n - 1 = 4
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I4 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I4", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Passes through the loop: n = 5, found last
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I5 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I5", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Passes through the loop: n = 5, not found
        data = sample()
        # Expected: len(data["intersections"]) is 6
        # Actual: len(data["intersections"]) is 6
        add_intersection(data, "I6", "Library")
        self.assertEqual(len(data["intersections"]), 6)


if __name__ == "__main__":
    unittest.main()
