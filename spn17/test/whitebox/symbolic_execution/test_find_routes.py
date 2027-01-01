"""White-box testing, symbolic execution.

Function: traffic_app.routes.find_routes
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] start is not an intersection
    [2] end is not an intersection
    [3] start == end
    [4] a road joins start and end
    [5] that road is blocked by an incident

Symbolic execution tree:
    [1]?
      yes:
        => path no_start
      no:
        [2]?
          yes:
            => path no_end
          no:
            [3]?
              yes:
                => path same
              no:
                [4]?
                  yes:
                    [5]?
                      yes:
                        => path blocked
                      no:
                        => path found
                  no:
                    => path no_road
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import incident, road, sample, trace_path
from traffic_app.routes import find_routes


SYMBOLS = {
    "start": "String",
    "end": "String",
    "has_road": "Bool",
    "is_blocked": "Bool",
}
DOMAIN = ["is_id(start)", "is_id(end)"]
CONDITIONS = {
    1: "Not(known_place(start))",
    2: "Not(known_place(end))",
    3: "start == end",
    4: "has_road",
    5: "is_blocked",
}
PATHS = {
    "no_start": [1],
    "no_end": [-1, 2],
    "same": [-1, -2, 3],
    "no_road": [-1, -2, -3, -4],
    "blocked": [-1, -2, -3, 4, 5],
    "found": [-1, -2, -3, 4, -5],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(start, end, has_road, is_blocked):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1", start, end)] if has_road else [],
        incidents=[incident("N1", severity="high")] if is_blocked else [],
    )
    return find_routes(data, start, end)


class FindRoutesSymbolicExecutionTest(unittest.TestCase):

    def test_no_start(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Path condition: [1]
        # z3 solution: start = "I", end = "0", has_road = False, is_blocked =
        #   False
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            run(start="I", end="0", has_road=False, is_blocked=False)

    def test_no_end(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Path condition: NOT [1] AND [2]
        # z3 solution: start = "I1", end = "I", has_road = False, is_blocked =
        #   False
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            run(start="I1", end="I", has_road=False, is_blocked=False)

    def test_same(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: start = "I1", end = "I1", has_road = False, is_blocked =
        #   False
        # Expected: ValueError containing "are the same"
        # Actual: ValueError: Start and end are the same.
        with self.assertRaisesRegex(ValueError, "are the same"):
            run(start="I1", end="I1", has_road=False, is_blocked=False)

    def test_no_road(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: start = "I2", end = "I1", has_road = False, is_blocked =
        #   False
        # Expected: []
        # Actual: []
        result = run(start="I2", end="I1", has_road=False, is_blocked=False)
        self.assertEqual(result, [])

    def test_blocked(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND [5]
        # z3 solution: start = "I2", end = "I1", has_road = True, is_blocked =
        #   True
        # Expected: []
        # Actual: []
        result = run(start="I2", end="I1", has_road=True, is_blocked=True)
        self.assertEqual(result, [])

    def test_found(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4] AND NOT [5]
        # z3 solution: start = "I2", end = "I1", has_road = True, is_blocked =
        #   False
        # Expected: [["R1"]]
        # Actual: [["R1"]]
        result = run(start="I2", end="I1", has_road=True, is_blocked=False)
        self.assertEqual(result, [["R1"]])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.find_routes
        # Expected: z3 solves all 6 path conditions, the solved inputs take 6
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 6 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(find_routes, lambda: run(**values)))
        self.assertEqual(len(traces), 6)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
