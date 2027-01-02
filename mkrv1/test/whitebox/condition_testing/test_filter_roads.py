"""White-box testing, condition testing.

Function: traffic_app.roads.filter_roads
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] value is not None
    a=T: test_all_filters
    a=F: test_minimum_too_short

Condition 2:
    [a] _is_number(value)
    a=T: test_all_filters
    a=F: test_minimum_type

Condition 3:
    [a] value < 0
    a=T: test_minimum_negative
    a=F: test_all_filters

Condition 4:
    [a] min_distance is not None
    [b] max_distance is not None
    [c] min_distance > max_distance
    a=T b=T c=T: test_range_reversed
    a=T b=T c=F: test_all_filters
    a=T b=F c=T: impossible, a missing limit is None, so min_distance >
        max_distance cannot be evaluated
    a=T b=F c=F: impossible, a missing limit is None, so min_distance >
        max_distance cannot be evaluated
    a=F b=T c=T: impossible, a missing limit is None, so min_distance >
        max_distance cannot be evaluated
    a=F b=T c=F: impossible, a missing limit is None, so min_distance >
        max_distance cannot be evaluated
    a=F b=F c=T: impossible, a missing limit is None, so min_distance >
        max_distance cannot be evaluated
    a=F b=F c=F: impossible, a missing limit is None, so min_distance >
        max_distance cannot be evaluated

Condition 5:
    [a] intersection_id is not None
    [b] _intersection_exists(data, intersection_id)
    a=T b=T: test_all_filters
    a=T b=F: test_no_limits_unknown_place
    a=F b=T: impossible, intersection_id is None, and no intersection has the
        ID None
    a=F b=F: test_minimum_too_short

Condition 6:
    [a] intersection_id is not None
    [b] intersection_id not in (road["start"], road["end"])
    a=T b=T: test_all_filters
    a=T b=F: test_all_filters
    a=F b=T: test_minimum_too_short
    a=F b=F: impossible, intersection_id is None, and no road starts or ends at
        None

Condition 7:
    [a] min_distance is not None
    [b] road["distance"] < min_distance
    a=T b=T: test_minimum_too_short
    a=T b=F: test_all_filters
    a=F b=T: impossible, min_distance is None, so the distance cannot be
        compared with it
    a=F b=F: impossible, min_distance is None, so the distance cannot be
        compared with it

Condition 8:
    [a] max_distance is not None
    [b] road["distance"] > max_distance
    a=T b=T: test_all_filters
    a=T b=F: test_all_filters
    a=F b=T: impossible, max_distance is None, so the distance cannot be
        compared with it
    a=F b=F: impossible, max_distance is None, so the distance cannot be
        compared with it
"""

import unittest

from testing_helpers import road, sample
from traffic_app.roads import filter_roads


class FilterRoadsConditionTest(unittest.TestCase):

    def test_all_filters(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Conditions: 1: a=T; 2: a=T; 3: a=F; 4: a=T b=T c=F; 5: a=T b=T; 6:
        #   a=T b=F; 6: a=T b=T; 7: a=T b=F; 8: a=T b=F; 8: a=T b=T
        data = sample()
        # Expected: IDs ["R1", "R3"]
        # Actual: IDs ["R1", "R3"]
        result = filter_roads(data, "I1", 1, 3)
        self.assertEqual([item["id"] for item in result], ["R1", "R3"])

    def test_minimum_too_short(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Conditions: 1: a=F; 5: a=F b=F; 6: a=F b=T; 7: a=T b=T
        data = sample(roads=[road("R1", "I1", "I2", 2.0)])
        # Expected: []
        # Actual: []
        result = filter_roads(data, min_distance=2.5)
        self.assertEqual(result, [])

    def test_minimum_type(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Conditions: 2: a=F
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
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Conditions: 3: a=T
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
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Conditions: 4: a=T b=T c=T
        data = sample()
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            filter_roads(data, min_distance=5, max_distance=4)
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_limits_unknown_place(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Conditions: 5: a=T b=F
        data = sample()
        # Expected: ValueError containing "X does not exist"
        # Actual: ValueError: Intersection X does not exist.
        with self.assertRaisesRegex(ValueError, "X does not exist"):
            filter_roads(data, "X")
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
