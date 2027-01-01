"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.connect_road
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Road: existing / unknown.
    Start: existing / unknown.
    End: existing / unknown.
    Ends: different / same.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import connect_road


class ConnectRoadEquivalencePartitioningTest(unittest.TestCase):

    def test_valid(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Class: valid, all existing, ends different
        data = sample()
        # Expected: result["end"] is "I5"
        # Actual: result["end"] is "I5"
        result = connect_road(data, "R1", "I3", "I5")
        self.assertEqual(result["end"], "I5")
        self.assertEqual(data["roads"][0]["start"], "I3")

    def test_reversed_ends(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Class: valid, ends swapped
        data = sample()
        # Expected: result["start"] is "I2"
        # Actual: result["start"] is "I2"
        result = connect_road(data, "R1", "I2", "I1")
        self.assertEqual(result["start"], "I2")
        self.assertEqual(result["end"], "I1")

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "Road R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R9 does not exist"):
            connect_road(data, "R9", "I1", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_start(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Class: invalid, start unknown
        data = sample()
        # Expected: ValueError containing "Intersection I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection I9 does not exist"
        ):
            connect_road(data, "R1", "I9", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_end(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Class: invalid, end unknown
        data = sample()
        # Expected: ValueError containing "Intersection I9 does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(
            ValueError, "Intersection I9 does not exist"
        ):
            connect_road(data, "R1", "I1", "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_same_ends(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.connect_road
        # Class: invalid, start = end
        data = sample()
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            connect_road(data, "R1", "I2", "I2")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
