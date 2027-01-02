"""White-box testing, symbolic execution.

Function: traffic_app.roads.validate_road
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] road is not a dict
    [2] a field is missing
    [3] the ID is not non-empty text
    [4] the name is not non-empty text
    [5] the distance is not a number
    [6] the distance is not in (0, 100]
    [7] start == end
    [8] start does not exist
    [9] end does not exist
    [10] another road has this ID

Symbolic execution tree:
    [1]?
      yes:
        => path not_dict
      no:
        [2]?
          yes:
            => path missing_field
          no:
            [3]?
              yes:
                => path bad_id
              no:
                [4]?
                  yes:
                    => path bad_name
                  no:
                    [5]?
                      yes:
                        => path distance_type
                      no:
                        [6]?
                          yes:
                            => path distance_range
                          no:
                            [7]?
                              yes:
                                => path same_ends
                              no:
                                [8]?
                                  yes:
                                    => path no_start
                                  no:
                                    [9]?
                                      yes:
                                        => path no_end
                                      no:
                                        [10]?
                                          yes:
                                            => path duplicate
                                          no:
                                            => path valid
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.roads import validate_road


SYMBOLS = {
    "is_dict": "Bool",
    "has_all_fields": "Bool",
    "road_id": "String",
    "name": "String",
    "is_number": "Bool",
    "distance": "Real",
    "start": "String",
    "end": "String",
}
DOMAIN = [
    "Or(Length(road_id) == 0, is_id(road_id))",
    "Or(Length(name) == 0, is_word(name))",
    "distance >= -200",
    "distance <= 200",
    "is_id(start)",
    "is_id(end)",
]
CONDITIONS = {
    1: "Not(is_dict)",
    2: "Not(has_all_fields)",
    3: "Length(road_id) == 0",
    4: "Length(name) == 0",
    5: "Not(is_number)",
    6: "Or(distance <= 0, distance > 100)",
    7: "start == end",
    8: "Not(known_place(start))",
    9: "Not(known_place(end))",
    10: "known_road(road_id)",
}
PATHS = {
    "not_dict": [1],
    "missing_field": [-1, 2],
    "bad_id": [-1, -2, 3],
    "bad_name": [-1, -2, -3, 4],
    "distance_type": [-1, -2, -3, -4, 5],
    "distance_range": [-1, -2, -3, -4, -5, 6],
    "same_ends": [-1, -2, -3, -4, -5, -6, 7],
    "no_start": [-1, -2, -3, -4, -5, -6, -7, 8],
    "no_end": [-1, -2, -3, -4, -5, -6, -7, -8, 9],
    "duplicate": [-1, -2, -3, -4, -5, -6, -7, -8, -9, 10],
    "valid": [-1, -2, -3, -4, -5, -6, -7, -8, -9, -10],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(
    is_dict, has_all_fields, road_id, name, is_number, distance, start, end
):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    new_road = {"id": road_id, "name": name, "start": start, "end": end}
    if has_all_fields:
        new_road["distance"] = distance if is_number else "far"
    return validate_road(data, new_road if is_dict else list(new_road))


class ValidateRoadSymbolicExecutionTest(unittest.TestCase):

    def test_not_dict(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: [1]
        # z3 solution: is_dict = False, has_all_fields = False, road_id = "",
        #   name = "", is_number = False, distance = 0.0, start = "0", end =
        #   "0"
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Road must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            run(
                is_dict=False,
                has_all_fields=False,
                road_id="",
                name="",
                is_number=False,
                distance=0.0,
                start="0",
                end="0",
            )

    def test_missing_field(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND [2]
        # z3 solution: is_dict = True, has_all_fields = False, road_id = "",
        #   name = "", is_number = False, distance = 0.0, start = "0", end =
        #   "0"
        # Expected: ValueError containing "missing: distance"
        # Actual: ValueError: Road is missing: distance.
        with self.assertRaisesRegex(ValueError, "missing: distance"):
            run(
                is_dict=True,
                has_all_fields=False,
                road_id="",
                name="",
                is_number=False,
                distance=0.0,
                start="0",
                end="0",
            )

    def test_bad_id(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "",
        #   name = "", is_number = False, distance = 0.0, start = "0", end =
        #   "0"
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Road ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="",
                name="",
                is_number=False,
                distance=0.0,
                start="0",
                end="0",
            )

    def test_bad_name(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "0",
        #   name = "", is_number = False, distance = 0.0, start = "0", end =
        #   "0"
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Road name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="0",
                name="",
                is_number=False,
                distance=0.0,
                start="0",
                end="0",
            )

    def test_distance_type(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "0",
        #   name = "a", is_number = False, distance = 0.0, start = "0", end =
        #   "0"
        # Expected: ValueError containing "must be a number"
        # Actual: ValueError: Distance must be a number.
        with self.assertRaisesRegex(ValueError, "must be a number"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="0",
                name="a",
                is_number=False,
                distance=0.0,
                start="0",
                end="0",
            )

    def test_distance_range(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND [6]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "0",
        #   name = "a", is_number = True, distance = 101.0, start = "0", end =
        #   "0"
        # Expected: ValueError containing "greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(ValueError, "greater than 0"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="0",
                name="a",
                is_number=True,
                distance=101.0,
                start="0",
                end="0",
            )

    def test_same_ends(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND [7]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "0",
        #   name = "a", is_number = True, distance = 0.5, start = "0", end =
        #   "0"
        # Expected: ValueError containing "two different"
        # Actual: ValueError: A road must connect two different intersections.
        with self.assertRaisesRegex(ValueError, "two different"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="0",
                name="a",
                is_number=True,
                distance=0.5,
                start="0",
                end="0",
            )

    def test_no_start(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND [8]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "0",
        #   name = "a", is_number = True, distance = 0.5, start = "I", end =
        #   "0"
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="0",
                name="a",
                is_number=True,
                distance=0.5,
                start="I",
                end="0",
            )

    def test_no_end(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND [9]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "0",
        #   name = "a", is_number = True, distance = 0.5, start = "I1", end =
        #   "I"
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Intersection I does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="0",
                name="a",
                is_number=True,
                distance=0.5,
                start="I1",
                end="I",
            )

    def test_duplicate(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND NOT [9] AND [10]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "R1",
        #   name = "a", is_number = True, distance = 0.5, start = "I2", end =
        #   "I1"
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Road R1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            run(
                is_dict=True,
                has_all_fields=True,
                road_id="R1",
                name="a",
                is_number=True,
                distance=0.5,
                start="I2",
                end="I1",
            )

    def test_valid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5] AND NOT [6] AND NOT [7] AND NOT [8] AND NOT [9] AND NOT [10]
        # z3 solution: is_dict = True, has_all_fields = True, road_id = "R",
        #   name = "a", is_number = True, distance = 0.5, start = "I2", end =
        #   "I1"
        # Expected: True
        # Actual: True
        result = run(
            is_dict=True,
            has_all_fields=True,
            road_id="R",
            name="a",
            is_number=True,
            distance=0.5,
            start="I2",
            end="I1",
        )
        self.assertTrue(result)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.validate_road
        # Expected: z3 solves all 11 path conditions, the solved inputs take 11
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 11 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(validate_road, lambda: run(**values)))
        self.assertEqual(len(traces), 11)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
