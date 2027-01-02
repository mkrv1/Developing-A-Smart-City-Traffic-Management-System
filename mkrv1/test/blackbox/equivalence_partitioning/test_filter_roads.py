"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Intersection: not given / known / unknown.
    Minimum: not given / valid / negative / not a number.
    Maximum: same.
    Range: normal / equal / reversed.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import filter_roads


class FilterRoadsEquivalencePartitioningTest(unittest.TestCase):

    def test_no_filters(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: valid, nothing given
        data = sample()
        # Expected: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        # Actual: IDs ["R1", "R2", "R3", "R4", "R5", "R6", "R7"]
        result = filter_roads(data)
        self.assertEqual(
            [item["id"] for item in result],
            ["R1", "R2", "R3", "R4", "R5", "R6", "R7"],
        )

    def test_by_intersection(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: valid, intersection known
        data = sample()
        # Expected: IDs ["R6", "R7"]
        # Actual: IDs ["R6", "R7"]
        result = filter_roads(data, "I5")
        self.assertEqual([item["id"] for item in result], ["R6", "R7"])

    def test_all_filters(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: valid, all given
        data = sample()
        # Expected: IDs ["R1", "R3"]
        # Actual: IDs ["R1", "R3"]
        result = filter_roads(data, "I1", 1, 3)
        self.assertEqual([item["id"] for item in result], ["R1", "R3"])

    def test_equal_range(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: valid, minimum = maximum
        data = sample()
        # Expected: IDs ["R5"]
        # Actual: IDs ["R5"]
        result = filter_roads(data, min_distance=2.0, max_distance=2.0)
        self.assertEqual([item["id"] for item in result], ["R5"])

    def test_reversed_range(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: invalid, minimum > maximum
        data = sample()
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=3, max_distance=2)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_negative_minimum(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: invalid, minimum negative
        data = sample()
        # Expected: ValueError containing "cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(ValueError, "cannot be negative"):
            filter_roads(data, min_distance=-1)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_text_maximum(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: invalid, maximum not a number
        data = sample()
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Maximum distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            filter_roads(data, max_distance="far")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_intersection(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Class: invalid, intersection unknown
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            filter_roads(data, "I9")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
