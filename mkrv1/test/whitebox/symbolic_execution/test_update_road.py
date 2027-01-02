"""White-box testing, symbolic execution.

Function: traffic_app.roads.update_road
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the road does not exist
    [2] changes is not a non-empty dict
    [3] changes has an ID
    [4] changes has an unknown field
    [5] validate_road(updated road) raises

Symbolic execution tree:
    [1]?
      yes:
        => path no_road
      no:
        [2]?
          yes:
            => path bad_changes
          no:
            [3]?
              yes:
                => path has_id
              no:
                [4]?
                  yes:
                    => path unknown
                  no:
                    [5]?
                      yes:
                        => path invalid_result
                      no:
                        => path updated
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.roads import update_road


SYMBOLS = {
    "road_id": "String",
    "has_changes": "Bool",
    "changes_id": "Bool",
    "changes_unknown": "Bool",
    "distance": "Real",
}
DOMAIN = ["is_id(road_id)", "distance >= -200", "distance <= 200"]
CONDITIONS = {
    1: "Not(known_road(road_id))",
    2: "Not(has_changes)",
    3: "changes_id",
    4: "changes_unknown",
    5: "Or(distance <= 0, distance > 100)",
}
PATHS = {
    "no_road": [1],
    "bad_changes": [-1, 2],
    "has_id": [-1, -2, 3],
    "unknown": [-1, -2, -3, 4],
    "invalid_result": [-1, -2, -3, -4, 5],
    "updated": [-1, -2, -3, -4, -5],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(road_id, has_changes, changes_id, changes_unknown, distance):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    changes = {}
    if has_changes:
        changes["distance"] = distance
        if changes_id:
            changes["id"] = "R8"
        if changes_unknown:
            changes["lanes"] = 2
    return update_road(data, road_id, changes)


class UpdateRoadSymbolicExecutionTest(unittest.TestCase):

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Path condition: [1]
        # z3 solution: road_id = "R", has_changes = False, changes_id = False,
        #   changes_unknown = False, distance = 0.0
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            run(
                road_id="R",
                has_changes=False,
                changes_id=False,
                changes_unknown=False,
                distance=0.0,
            )

    def test_bad_changes(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Path condition: NOT [1] AND [2]
        # z3 solution: road_id = "R1", has_changes = False, changes_id = False,
        #   changes_unknown = False, distance = 0.0
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            run(
                road_id="R1",
                has_changes=False,
                changes_id=False,
                changes_unknown=False,
                distance=0.0,
            )

    def test_has_id(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: road_id = "R1", has_changes = True, changes_id = True,
        #   changes_unknown = False, distance = 0.0
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            run(
                road_id="R1",
                has_changes=True,
                changes_id=True,
                changes_unknown=False,
                distance=0.0,
            )

    def test_unknown(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: road_id = "R1", has_changes = True, changes_id = False,
        #   changes_unknown = True, distance = 0.0
        # Expected: ValueError containing "Unknown road field: lanes"
        # Actual: ValueError: Unknown road field: lanes.
        with self.assertRaisesRegex(ValueError, "Unknown road field: lanes"):
            run(
                road_id="R1",
                has_changes=True,
                changes_id=False,
                changes_unknown=True,
                distance=0.0,
            )

    def test_invalid_result(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: road_id = "R1", has_changes = True, changes_id = False,
        #   changes_unknown = False, distance = 101.0
        # Expected: ValueError containing "Distance must be greater than 0"
        # Actual: ValueError: Distance must be greater than 0 and at most 100
        #   km.
        with self.assertRaisesRegex(
            ValueError, "Distance must be greater than 0"
        ):
            run(
                road_id="R1",
                has_changes=True,
                changes_id=False,
                changes_unknown=False,
                distance=101.0,
            )

    def test_updated(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # z3 solution: road_id = "R1", has_changes = True, changes_id = False,
        #   changes_unknown = False, distance = 0.5
        # Expected: result["distance"] is 0.5
        # Actual: result["distance"] is 0.5
        result = run(
            road_id="R1",
            has_changes=True,
            changes_id=False,
            changes_unknown=False,
            distance=0.5,
        )
        self.assertEqual(result["distance"], 0.5)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Expected: z3 solves all 6 path conditions, the solved inputs take 6
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 6 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(update_road, lambda: run(**values)))
        self.assertEqual(len(traces), 6)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
