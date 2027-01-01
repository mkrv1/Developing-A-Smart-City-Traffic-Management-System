"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.add_intersection
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    ID: new / existing / empty / not text.
    Name: text / empty / not text.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_intersection


class AddIntersectionEquivalencePartitioningTest(unittest.TestCase):

    def test_valid(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: valid, ID new, name text
        data = sample()
        # Expected: {"id": "I6", "name": "Library"}
        # Actual: {"id": "I6", "name": "Library"}
        result = add_intersection(data, "I6", "Library")
        self.assertEqual(result, {"id": "I6", "name": "Library"})
        self.assertEqual(len(data["intersections"]), 6)

    def test_first_intersection(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: valid, ID new, no intersections yet
        data = sample(intersections=[])
        # Expected: {"id": "I1", "name": "Station"}
        # Actual: {"id": "I1", "name": "Station"}
        result = add_intersection(data, "I1", "Station")
        self.assertEqual(result, {"id": "I1", "name": "Station"})

    def test_existing_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: invalid, ID existing
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I1", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: invalid, ID empty
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, "", "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_number_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: invalid, ID not text
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, 6, "Library")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_name(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: invalid, name empty
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", " ")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_none_name(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Class: invalid, name not text
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", None)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
