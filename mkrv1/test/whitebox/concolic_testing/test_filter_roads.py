"""White-box testing, concolic testing.

Function: traffic_app.roads.filter_roads
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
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
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.roads import filter_roads


SYMBOLS = {
    "min_given": "Bool",
    "min_is_number": "Bool",
    "minimum": "Real",
    "max_given": "Bool",
    "max_is_number": "Bool",
    "maximum": "Real",
    "place_given": "Bool",
    "place": "String",
    "roads": "Int",
}
DOMAIN = [
    "minimum >= -20",
    "minimum <= 20",
    "maximum >= -20",
    "maximum <= 20",
    "is_id(place)",
    "roads >= 0",
    "roads <= 1",
]
CONDITIONS = {
    1: "min_given",
    2: "Not(min_is_number)",
    3: "minimum < 0",
    4: "max_given",
    5: "Not(max_is_number)",
    6: "maximum < 0",
    7: "And(min_given, max_given, minimum > maximum)",
    8: "And(place_given, Not(known_place(place)))",
    9: "roads == 1",
    10: 'And(place_given, place != "I1", place != "I2")',
    11: "And(min_given, minimum > 2)",
    12: "And(max_given, maximum < 2)",
}
PATHS = {
    "minimum_type": [1, 2],
    "minimum_negative": [1, -2, 3],
    "maximum_type": [-1, 4, 5],
    "maximum_negative": [-1, 4, -5, 6],
    "minimum_maximum_type": [1, -2, -3, 4, 5],
    "minimum_maximum_negative": [1, -2, -3, 4, -5, 6],
    "range_reversed": [1, -2, -3, 4, -5, -6, 7],
    "no_limits_unknown_place": [-1, -4, -7, 8],
    "no_limits_no_roads": [-1, -4, -7, -8, -9],
    "no_limits_other_place": [-1, -4, -7, -8, 9, 10],
    "no_limits_kept": [-1, -4, -7, -8, 9, -10, -11, -12],
    "maximum_unknown_place": [-1, 4, -5, -6, -7, 8],
    "maximum_no_roads": [-1, 4, -5, -6, -7, -8, -9],
    "maximum_other_place": [-1, 4, -5, -6, -7, -8, 9, 10],
    "maximum_too_long": [-1, 4, -5, -6, -7, -8, 9, -10, -11, 12],
    "maximum_kept": [-1, 4, -5, -6, -7, -8, 9, -10, -11, -12],
    "minimum_unknown_place": [1, -2, -3, -4, -7, 8],
    "minimum_no_roads": [1, -2, -3, -4, -7, -8, -9],
    "minimum_other_place": [1, -2, -3, -4, -7, -8, 9, 10],
    "minimum_too_short": [1, -2, -3, -4, -7, -8, 9, -10, 11],
    "minimum_kept": [1, -2, -3, -4, -7, -8, 9, -10, -11, -12],
    "both_limits_unknown_place": [1, -2, -3, 4, -5, -6, -7, 8],
    "both_limits_no_roads": [1, -2, -3, 4, -5, -6, -7, -8, -9],
    "both_limits_other_place": [1, -2, -3, 4, -5, -6, -7, -8, 9, 10],
    "both_limits_too_short": [1, -2, -3, 4, -5, -6, -7, -8, 9, -10, 11],
    "both_limits_too_long": [1, -2, -3, 4, -5, -6, -7, -8, 9, -10, -11, 12],
    "both_limits_kept": [1, -2, -3, 4, -5, -6, -7, -8, 9, -10, -11, -12],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "min_given": True,
    "min_is_number": True,
    "minimum": 0.0,
    "max_given": True,
    "max_is_number": True,
    "maximum": 2.0,
    "place_given": False,
    "place": "0",
    "roads": 1,
}


def run(
    min_given,
    min_is_number,
    minimum,
    max_given,
    max_is_number,
    maximum,
    place_given,
    place,
    roads,
):
    """Build the inputs from the symbols and call the function."""
    data = sample(roads=[road("R1", "I1", "I2", 2.0)][:roads])
    if not min_is_number:
        minimum = "low"
    if not max_is_number:
        maximum = "high"
    return filter_roads(
        data,
        place if place_given else None,
        minimum if min_given else None,
        maximum if max_given else None,
    )


class FilterRoadsConcolicTest(unittest.TestCase):

    def test_iteration_1_both_limits_kept(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND NOT [11]
        #   AND NOT [12]
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=2.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_iteration_2_both_limits_too_long(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND
        #   NOT [11], negate [12] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND NOT [11]
        #   AND [12]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_3_both_limits_too_short(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10],
        #   negate [11] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND [11]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=3.0,
            max_given=True,
            max_is_number=True,
            maximum=3.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_4_both_limits_other_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND [9], negate [10] and
        #   solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND [10]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=0.0,
            place_given=True,
            place="I5",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_5_both_limits_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8], negate [9] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND NOT [9]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=0,
        )
        self.assertEqual(result, [])

    def test_iteration_6_both_limits_unknown_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7], negate [8] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND [8]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                min_given=True,
                min_is_number=True,
                minimum=0.0,
                max_given=True,
                max_is_number=True,
                maximum=0.0,
                place_given=True,
                place="I",
                roads=0,
            )

    def test_iteration_7_range_reversed(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5] AND NOT [6], negate [7] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND [7]
        # Expected: ValueError containing "cannot be greater"
        # Actual: ValueError: Minimum distance cannot be greater than maximum
        #   distance.
        with self.assertRaisesRegex(ValueError, "cannot be greater"):
            run(
                min_given=True,
                min_is_number=True,
                minimum=0.5,
                max_given=True,
                max_is_number=True,
                maximum=0.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_8_minimum_maximum_negative(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4] AND NOT
        #   [5], negate [6] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   [6]
        # Expected: ValueError containing "Maximum distance cannot be negative"
        # Actual: ValueError: Maximum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Maximum distance cannot be negative"
        ):
            run(
                min_given=True,
                min_is_number=True,
                minimum=0.0,
                max_given=True,
                max_is_number=True,
                maximum=-1.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_9_minimum_maximum_type(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3] AND [4], negate
        #   [5] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
        # Expected: ValueError containing "Maximum distance must be a number"
        # Actual: ValueError: Maximum distance must be a number.
        with self.assertRaisesRegex(
            ValueError, "Maximum distance must be a number"
        ):
            run(
                min_given=True,
                min_is_number=True,
                minimum=0.0,
                max_given=True,
                max_is_number=False,
                maximum=0.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_10_minimum_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3], negate [4] and
        #   solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND NOT [9]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=0,
        )
        self.assertEqual(result, [])

    def test_iteration_11_minimum_negative(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1] AND NOT [2], negate [3] and solve
        # Path condition: [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "Minimum distance cannot be negative"
        # Actual: ValueError: Minimum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance cannot be negative"
        ):
            run(
                min_given=True,
                min_is_number=True,
                minimum=-1.0,
                max_given=False,
                max_is_number=False,
                maximum=0.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_12_minimum_type(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2]
        # Expected: ValueError containing "Minimum distance must be a number"
        # Actual: ValueError: Minimum distance must be a number.
        with self.assertRaisesRegex(
            ValueError, "Minimum distance must be a number"
        ):
            run(
                min_given=True,
                min_is_number=False,
                minimum=0.0,
                max_given=False,
                max_is_number=False,
                maximum=0.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_13_no_limits_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND NOT [8] AND NOT
        #   [9]
        # Expected: []
        # Actual: []
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=0,
        )
        self.assertEqual(result, [])

    def test_iteration_14_minimum_kept(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 10: keep [1] AND NOT [2] AND NOT [3] AND NOT [4] AND
        #   NOT [7] AND NOT [8], negate [9] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND NOT [11] AND NOT [12]
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_iteration_15_minimum_unknown_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 10: keep [1] AND NOT [2] AND NOT [3] AND NOT [4] AND
        #   NOT [7], negate [8] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND [8]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                min_given=True,
                min_is_number=True,
                minimum=0.0,
                max_given=False,
                max_is_number=False,
                maximum=0.0,
                place_given=True,
                place="I",
                roads=0,
            )

    def test_iteration_16_no_limits_kept(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 13: keep NOT [1] AND NOT [4] AND NOT [7] AND NOT [8],
        #   negate [9] and solve
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND NOT [8] AND [9]
        #   AND NOT [10] AND NOT [11] AND NOT [12]
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_iteration_17_no_limits_unknown_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 13: keep NOT [1] AND NOT [4] AND NOT [7], negate [8]
        #   and solve
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND [8]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                min_given=False,
                min_is_number=False,
                minimum=0.0,
                max_given=False,
                max_is_number=False,
                maximum=0.0,
                place_given=True,
                place="I",
                roads=0,
            )

    def test_iteration_18_maximum_type(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 13: keep NOT [1], negate [4] and solve
        # Path condition: NOT [1] AND [4] AND [5]
        # Expected: ValueError containing "Maximum distance must be a number"
        # Actual: ValueError: Maximum distance must be a number.
        with self.assertRaisesRegex(
            ValueError, "Maximum distance must be a number"
        ):
            run(
                min_given=False,
                min_is_number=False,
                minimum=0.0,
                max_given=True,
                max_is_number=False,
                maximum=0.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_19_minimum_too_short(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 14: keep [1] AND NOT [2] AND NOT [3] AND NOT [4] AND
        #   NOT [7] AND NOT [8] AND [9] AND NOT [10], negate [11] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND [11]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=3.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_20_minimum_other_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 14: keep [1] AND NOT [2] AND NOT [3] AND NOT [4] AND
        #   NOT [7] AND NOT [8] AND [9], negate [10] and solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND [9] AND [10]
        # Expected: []
        # Actual: []
        result = run(
            min_given=True,
            min_is_number=True,
            minimum=0.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=True,
            place="I3",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_21_no_limits_other_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 16: keep NOT [1] AND NOT [4] AND NOT [7] AND NOT [8]
        #   AND [9], negate [10] and solve
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND NOT [8] AND [9]
        #   AND [10]
        # Expected: []
        # Actual: []
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=False,
            max_is_number=False,
            maximum=0.0,
            place_given=True,
            place="I3",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_22_maximum_no_roads(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 18: keep NOT [1] AND [4], negate [5] and solve
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND NOT [9]
        # Expected: []
        # Actual: []
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=0,
        )
        self.assertEqual(result, [])

    def test_iteration_23_maximum_too_long(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 22: keep NOT [1] AND [4] AND NOT [5] AND NOT [6] AND
        #   NOT [7] AND NOT [8], negate [9] and solve
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND NOT [11] AND [12]
        # Expected: []
        # Actual: []
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=0.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_iteration_24_maximum_unknown_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 22: keep NOT [1] AND [4] AND NOT [5] AND NOT [6] AND
        #   NOT [7], negate [8] and solve
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND [8]
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                min_given=False,
                min_is_number=False,
                minimum=0.0,
                max_given=True,
                max_is_number=True,
                maximum=0.0,
                place_given=True,
                place="I",
                roads=0,
            )

    def test_iteration_25_maximum_negative(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 22: keep NOT [1] AND [4] AND NOT [5], negate [6] and
        #   solve
        # Path condition: NOT [1] AND [4] AND NOT [5] AND [6]
        # Expected: ValueError containing "Maximum distance cannot be negative"
        # Actual: ValueError: Maximum distance cannot be negative.
        with self.assertRaisesRegex(
            ValueError, "Maximum distance cannot be negative"
        ):
            run(
                min_given=False,
                min_is_number=False,
                minimum=0.0,
                max_given=True,
                max_is_number=True,
                maximum=-1.0,
                place_given=False,
                place="0",
                roads=0,
            )

    def test_iteration_26_maximum_kept(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 23: keep NOT [1] AND [4] AND NOT [5] AND NOT [6] AND
        #   NOT [7] AND NOT [8] AND [9] AND NOT [10] AND NOT [11], negate [12]
        #   and solve
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND NOT [11] AND NOT [12]
        # Expected: IDs ["R1"]
        # Actual: IDs ["R1"]
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=2.0,
            place_given=False,
            place="0",
            roads=1,
        )
        self.assertEqual([item["id"] for item in result], ["R1"])

    def test_iteration_27_maximum_other_place(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # From iteration 23: keep NOT [1] AND [4] AND NOT [5] AND NOT [6] AND
        #   NOT [7] AND NOT [8] AND [9], negate [10] and solve
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND [9] AND [10]
        # Expected: []
        # Actual: []
        result = run(
            min_given=False,
            min_is_number=False,
            minimum=0.0,
            max_given=True,
            max_is_number=True,
            maximum=0.0,
            place_given=True,
            place="I5",
            roads=1,
        )
        self.assertEqual(result, [])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Expected: starting from SEED, negating and solving finds all 27
        #   paths, and each one executes different lines
        # Actual: 27 paths, 27 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(filter_roads, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 27)


if __name__ == "__main__":
    unittest.main()
