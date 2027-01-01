"""White-box testing, symbolic execution.

Function: traffic_app.roads.filter_roads
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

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

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            => path minimum_type
          no:
            [3]?
              yes:
                => path minimum_negative
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        => path minimum_maximum_type
                      no:
                        [6]?
                          yes:
                            => path minimum_maximum_negative
                          no:
                            [7]?
                              yes:
                                => path range_reversed
                              no:
                                [8]?
                                  yes:
                                    => path both_limits_unknown_place
                                  no:
                                    [9]?
                                      yes:
                                        [10]?
                                          yes:
                                            => path both_limits_other_place
                                          no:
                                            [11]?
                                              yes:
                                                => path both_limits_too_short
                                              no:
                                                [12]?
                                                  yes:
                                                    => path both_limits_too_long
                                                  no:
                                                    => path both_limits_kept
                                      no:
                                        => path both_limits_no_roads
                  no:
                    [7]?
                      yes: => infeasible
                      no:
                        [8]?
                          yes:
                            => path minimum_unknown_place
                          no:
                            [9]?
                              yes:
                                [10]?
                                  yes:
                                    => path minimum_other_place
                                  no:
                                    [11]?
                                      yes:
                                        => path minimum_too_short
                                      no:
                                        [12]?
                                          yes: => infeasible
                                          no:
                                            => path minimum_kept
                              no:
                                => path minimum_no_roads
      no:
        [4]?
          yes:
            [5]?
              yes:
                => path maximum_type
              no:
                [6]?
                  yes:
                    => path maximum_negative
                  no:
                    [7]?
                      yes: => infeasible
                      no:
                        [8]?
                          yes:
                            => path maximum_unknown_place
                          no:
                            [9]?
                              yes:
                                [10]?
                                  yes:
                                    => path maximum_other_place
                                  no:
                                    [11]?
                                      yes: => infeasible
                                      no:
                                        [12]?
                                          yes:
                                            => path maximum_too_long
                                          no:
                                            => path maximum_kept
                              no:
                                => path maximum_no_roads
          no:
            [7]?
              yes: => infeasible
              no:
                [8]?
                  yes:
                    => path no_limits_unknown_place
                  no:
                    [9]?
                      yes:
                        [10]?
                          yes:
                            => path no_limits_other_place
                          no:
                            [11]?
                              yes: => infeasible
                              no:
                                [12]?
                                  yes: => infeasible
                                  no:
                                    => path no_limits_kept
                      no:
                        => path no_limits_no_roads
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


class FilterRoadsSymbolicExecutionTest(unittest.TestCase):

    def test_minimum_type(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND [2]
        # z3 solution: min_given = True, min_is_number = False, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 0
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

    def test_minimum_negative(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND [3]
        # z3 solution: min_given = True, min_is_number = True, minimum = -1.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 0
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

    def test_maximum_type(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND [5]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = False, maximum = 0.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_maximum_negative(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND NOT [5] AND [6]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = -1.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_minimum_maximum_type(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = False, maximum = 0.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_minimum_maximum_negative(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   [6]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = -1.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_range_reversed(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND [7]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.5,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_no_limits_unknown_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND [8]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = True, place = "I", roads = 0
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

    def test_no_limits_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND NOT [8] AND NOT
        #   [9]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 0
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

    def test_no_limits_other_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND NOT [8] AND [9]
        #   AND [10]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = True, place = "I4", roads = 1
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
            place="I4",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_no_limits_kept(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND NOT [4] AND NOT [7] AND NOT [8] AND [9]
        #   AND NOT [10] AND NOT [11] AND NOT [12]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 1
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

    def test_maximum_unknown_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND [8]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = True, place = "I", roads = 0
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

    def test_maximum_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND NOT [9]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_maximum_other_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND [9] AND [10]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = True, place = "I5", roads = 1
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

    def test_maximum_too_long(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND NOT [11] AND [12]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = False, place = "0", roads = 1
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

    def test_maximum_kept(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: NOT [1] AND [4] AND NOT [5] AND NOT [6] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND NOT [11] AND NOT [12]
        # z3 solution: min_given = False, min_is_number = False, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 2.0, place_given
        #   = False, place = "0", roads = 1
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

    def test_minimum_unknown_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND [8]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = True, place = "I", roads = 0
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

    def test_minimum_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND NOT [9]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 0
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

    def test_minimum_other_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND [9] AND [10]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = True, place = "I4", roads = 1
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
            place="I4",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_minimum_too_short(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND [11]
        # z3 solution: min_given = True, min_is_number = True, minimum = 3.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 1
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

    def test_minimum_kept(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT [7]
        #   AND NOT [8] AND [9] AND NOT [10] AND NOT [11] AND NOT [12]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = False, max_is_number = False, maximum = 0.0,
        #   place_given = False, place = "0", roads = 1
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

    def test_both_limits_unknown_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND [8]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = True, place = "I", roads = 0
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

    def test_both_limits_no_roads(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND NOT [9]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = False, place = "0", roads = 0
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

    def test_both_limits_other_place(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND [10]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = True, place = "I3", roads = 1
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
            place="I3",
            roads=1,
        )
        self.assertEqual(result, [])

    def test_both_limits_too_short(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND [11]
        # z3 solution: min_given = True, min_is_number = True, minimum = 3.0,
        #   max_given = True, max_is_number = True, maximum = 3.0, place_given
        #   = False, place = "0", roads = 1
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

    def test_both_limits_too_long(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND NOT [11]
        #   AND [12]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 0.0, place_given
        #   = False, place = "0", roads = 1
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

    def test_both_limits_kept(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5] AND
        #   NOT [6] AND NOT [7] AND NOT [8] AND [9] AND NOT [10] AND NOT [11]
        #   AND NOT [12]
        # z3 solution: min_given = True, min_is_number = True, minimum = 0.0,
        #   max_given = True, max_is_number = True, maximum = 2.0, place_given
        #   = False, place = "0", roads = 1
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.filter_roads
        # Expected: z3 solves all 27 path conditions, the solved inputs take 27
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 27 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(filter_roads, lambda: run(**values)))
        self.assertEqual(len(traces), 27)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
