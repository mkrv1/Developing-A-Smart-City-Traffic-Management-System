"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.add_road
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    ID: new / existing / empty.
    Name: text / empty.
    Distance: normal / 0 / maximum / over maximum.
    Ends: different / same / unknown.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import add_road


class AddRoadEquivalencePartitioningTest(unittest.TestCase):

    def test_valid_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Class: valid, all valid, distance normal
        data = sample()
        # Expected: result["distance"] is 1.5
        # Actual: result["distance"] is 1.5
        result = add_road(data, "R8", "New Road", "I1", "I4", 1.5)
        self.assertEqual(result["distance"], 1.5)
        self.assertEqual(data["roads"][-1], result)

    def test_existing_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Class: invalid, ID already used
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_road(data, "R1", "Copy", "I1", "I4", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Class: invalid, ID empty
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_road(data, " ", "New Road", "I1", "I4", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_ends(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Class: invalid, start = end
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            add_road(data, "R8", "Loop", "I1", "I1", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_end(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.add_road
        # Class: invalid, end unknown
        data = sample()
        # Expected: ValueError containing "I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "I9 does not exist"):
            add_road(data, "R8", "Nowhere", "I1", "I9", 1)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
