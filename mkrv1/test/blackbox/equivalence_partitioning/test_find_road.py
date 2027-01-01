"""Black-box testing, equivalence partitioning.

Function: traffic_app.roads.find_road
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    ID type: text / empty / not text.
    ID match: first road / last road / none.
    Letter case: same / different.
"""

import unittest

from testing_helpers import sample
from traffic_app.roads import find_road


class FindRoadEquivalencePartitioningTest(unittest.TestCase):

    def test_first_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Class: valid, ID matches first road
        data = sample()
        # Expected: result["name"] is "Station Road"
        # Actual: result["name"] is "Station Road"
        result = find_road(data, "R1")
        self.assertEqual(result["name"], "Station Road")

    def test_last_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Class: valid, ID matches last road
        data = sample()
        # Expected: result["name"] is "Bypass"
        # Actual: result["name"] is "Bypass"
        result = find_road(data, "R7")
        self.assertEqual(result["name"], "Bypass")

    def test_unknown_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Class: valid, ID matches nothing
        data = sample()
        # Expected: None
        # Actual: None
        result = find_road(data, "R99")
        self.assertIsNone(result)

    def test_different_case(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Class: valid, ID differs only by case
        data = sample()
        # Expected: None
        # Actual: None
        result = find_road(data, "r1")
        self.assertIsNone(result)

    def test_empty_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Class: invalid, ID empty
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, "")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_number_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.find_road
        # Class: invalid, ID not text
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            find_road(data, 1)
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
