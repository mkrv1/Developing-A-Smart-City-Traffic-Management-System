"""White-box testing, branch testing.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] min_distance is given
    [2] min_distance is not a number
    [3] min_distance < 0
    [4] max_distance is given
    [5] max_distance is not a number
    [6] max_distance < 0
    [7] both are given and min_distance > max_distance
    [8] intersection_id is given and unknown
    [9] there is a road
    [10] intersection_id is given and is not on the road
    [11] min_distance is given and the road is shorter
    [12] max_distance is given and the road is longer

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F, 7T, 7F, 8T,
8F, 9T, 9F, 10T, 10F, 11T, 11F, 12T, 12F.
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import filter_roads


class FilterRoadsBranchTest(unittest.TestCase):

    def test_both_limits_too_long(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 1T, 2F, 3F, 4T, 5F, 6F, 7F, 8F, 9T, 10F, 11F, 12T
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, min_distance=1, max_distance=1.5)
        self.assertEqual(result, [])

    def test_no_limits_unknown_place(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 1F, 4F, 8T
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            filter_roads(data, "X")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_minimum_type(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 2T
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
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "Minimum distance cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance cannot be negative"
        ):
            filter_roads(data, min_distance=-0.5)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_maximum_type(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 5T
        data = sample()
        # Expected: ValueError containing "Maximum distance must be a number"
        # Actual: ValueError: Maximum distance must be a number.
        with self.assertRaisesRegex(
            ValueError, "Maximum distance must be a number"
        ):
            filter_roads(data, max_distance=True)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_maximum_negative(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 6T
        data = sample()
        # Expected: ValueError containing "Maximum distance cannot be negative"
        # Actual: ValueError: Maximum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Maximum distance cannot be negative"
        ):
            filter_roads(data, max_distance=-2)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_range_reversed(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 7T
        data = sample()
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=5, max_distance=4)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_limits_no_roads(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 9F
        data = sample(roads=[])
        # Expected: []
        # Actual: []
        result = filter_roads(data)
        self.assertEqual(result, [])

    def test_no_limits_other_place(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 10T
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, "I3")
        self.assertEqual(result, [])

    def test_no_limits_kept(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 12F
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = filter_roads(data, "I1")
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_minimum_too_short(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # New branches: 11T
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, min_distance=2.5)
        self.assertEqual(result, [])


if __name__ == "__main__":
    unittest.main()
