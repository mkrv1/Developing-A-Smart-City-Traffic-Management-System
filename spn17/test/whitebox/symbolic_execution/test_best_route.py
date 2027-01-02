"""White-box testing, symbolic execution.

Function: traffic_app.routes.best_route
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] start or end is invalid
    [2] there is no route

Symbolic execution tree:
    [1]?
      yes:
        => path invalid
      no:
        [2]?
          yes:
            => path no_route
          no:
            => path found
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.routes import best_route


SYMBOLS = {"start": "String", "end": "String", "has_road": "Bool"}
DOMAIN = ["is_id(start)", "is_id(end)", "start != end"]
CONDITIONS = {
    1: "Or(Not(known_place(start)), Not(known_place(end)))",
    2: "Not(has_road)",
}
PATHS = {
    "invalid": [1],
    "no_route": [-1, 2],
    "found": [-1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(start, end, has_road):
    """Build the inputs from the symbols and call the function."""
    data = sample(
        roads=[road("R1", start, end)] if has_road else [],
        traffic=[],
        incidents=[],
    )
    return best_route(data, start, end)


class BestRouteSymbolicExecutionTest(unittest.TestCase):

    def test_invalid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Path condition: [1]
        # z3 solution: start = "0", end = "I", has_road = False
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: 0.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            run(start="0", end="I", has_road=False)

    def test_no_route(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Path condition: NOT [1] AND [2]
        # z3 solution: start = "I3", end = "I1", has_road = False
        # Expected: None
        # Actual: None
        result = run(start="I3", end="I1", has_road=False)
        self.assertIsNone(result)

    def test_found(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: start = "I3", end = "I1", has_road = True
        # Expected: {"roads": ["R1"], "score": 1.0}
        # Actual: {"roads": ["R1"], "score": 1.0}
        result = run(start="I3", end="I1", has_road=True)
        self.assertEqual(result, {"roads": ["R1"], "score": 1.0})

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.best_route
        # Expected: z3 solves all 3 path conditions, the solved inputs take 3
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 3 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(best_route, lambda: run(**values)))
        self.assertEqual(len(traces), 3)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
