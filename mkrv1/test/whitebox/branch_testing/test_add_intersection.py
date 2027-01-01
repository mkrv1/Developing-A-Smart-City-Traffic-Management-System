"""White-box testing, branch testing.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] intersection_id is not non-empty text
    [2] name is not non-empty text
    [3] the ID already exists

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionBranchTest(unittest.TestCase):

    def test_duplicate(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # New branches: 1F, 2F, 3T
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I5 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I5", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_id(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, " ", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_invalid_name(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # New branches: 2T
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_added(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # New branches: 3F
        data = sample()
        # Expected: {"id": "I6", "name": "Park"}
        # Actual: {"id": "I6", "name": "Park"}
        result = add_intersection(data, "I6", "Park")
        self.assertEqual(result, {"id": "I6", "name": "Park"})
        self.assertEqual(data["intersections"][-1], result)


if __name__ == "__main__":
    unittest.main()
