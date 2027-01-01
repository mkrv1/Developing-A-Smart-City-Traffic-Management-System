"""White-box testing, statement testing.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

The function has 20 statements. Together the tests below execute all of them:
20 / 20 = 100% statement coverage.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import filter_roads


class FilterRoadsStatementTest(unittest.TestCase):

    def test_all_filters(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Statements: 15 new, 15 of 20 covered so far (75%)
        data = sample()
        # Expected: IDs ["R1", "R3"]
        # Actual: IDs ["R1", "R3"]
        result = filter_roads(data, "I1", 1, 3)
        self.assertEqual([item["id"] for item in result], ["R1", "R3"])

    def test_minimum_type(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Statements: 1 new, 16 of 20 covered so far (80%)
        data = sample()
        # Expected: ValueError containing "Minimum distance must be a number"
        # Actual: ValueError: Minimum distance must be a number.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance must be a number"
        ):
            filter_roads(data, min_distance="a")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_minimum_negative(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Statements: 1 new, 17 of 20 covered so far (85%)
        data = sample()
        # Expected: ValueError containing "Minimum distance cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance cannot be negative"
        ):
            filter_roads(data, min_distance=-0.5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_range_reversed(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Statements: 1 new, 18 of 20 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=5, max_distance=4)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_limits_unknown_place(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Statements: 1 new, 19 of 20 covered so far (95%)
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            filter_roads(data, "X")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_minimum_too_short(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Statements: 1 new, 20 of 20 covered so far (100%)
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, min_distance=2.5)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
