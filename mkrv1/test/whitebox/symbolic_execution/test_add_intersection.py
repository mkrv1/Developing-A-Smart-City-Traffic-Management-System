"""White-box testing, symbolic execution.

Function: traffic_app.roads.add_intersection
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] intersection_id is not non-empty text
    [2] name is not non-empty text
    [3] the ID already exists

Symbolic execution tree:
    [1]?
      yes:
        => path invalid_id
      no:
        [2]?
          yes:
            => path invalid_name
          no:
            [3]?
              yes:
                => path duplicate
              no:
                => path added
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import sample, trace_path
from traffic_app.roads import add_intersection


SYMBOLS = {"intersection_id": "String", "name": "String"}
DOMAIN = [
    "Or(Length(intersection_id) == 0, is_id(intersection_id))",
    "Or(Length(name) == 0, is_word(name))",
]
CONDITIONS = {
    1: "Length(intersection_id) == 0",
    2: "Length(name) == 0",
    3: "known_place(intersection_id)",
}
PATHS = {
    "invalid_id": [1],
    "invalid_name": [-1, 2],
    "duplicate": [-1, -2, 3],
    "added": [-1, -2, -3],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(intersection_id, name):
    """Build the inputs from the symbols and call the function."""
    data = sample()
    return add_intersection(data, intersection_id, name)


class AddIntersectionSymbolicExecutionTest(unittest.TestCase):

    def test_invalid_id(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Path condition: [1]
        # z3 solution: intersection_id = "", name = ""
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            run(intersection_id="", name="")

    def test_invalid_name(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Path condition: NOT [1] AND [2]
        # z3 solution: intersection_id = "0", name = ""
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            run(intersection_id="0", name="")

    def test_duplicate(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: intersection_id = "I1", name = "a"
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            run(intersection_id="I1", name="a")

    def test_added(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # z3 solution: intersection_id = "I", name = "a"
        # Expected: {"id": "I", "name": "a"}
        # Actual: {"id": "I", "name": "a"}
        result = run(intersection_id="I", name="a")
        self.assertEqual(result, {"id": "I", "name": "a"})

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Expected: z3 solves all 4 path conditions, the solved inputs take 4
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 4 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(add_intersection, lambda: run(**values)))
        self.assertEqual(len(traces), 4)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
