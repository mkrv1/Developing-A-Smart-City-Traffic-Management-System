"""White-box testing, symbolic execution.

Function: traffic_app.routes.alternative_route
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] start or end is invalid
    [2] there are fewer than two routes

Symbolic execution tree:
    [1]?
      yes:
        => path invalid
      no:
        [2]?
          yes:
            => path too_few
          no:
            => path found
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import road, sample, trace_path
from traffic_app.routes import alternative_route


SYMBOLS = {"start": "String", "end": "String", "routes": "Int"}
DOMAIN = [
    "is_id(start)",
    "is_id(end)",
    "start != end",
    "routes >= 0",
    "routes <= 2",
]
CONDITIONS = {
    1: "Or(Not(known_place(start)), Not(known_place(end)))",
    2: "routes < 2",
}
PATHS = {
    "invalid": [1],
    "too_few": [-1, 2],
    "found": [-1, -2],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(start, end, routes):
    """Build the inputs from the symbols and call the function."""
    roads = [road("R1", start, end, 1.0), road("R2", start, end, 2.0)][:routes]
    data = sample(roads=roads, traffic=[], incidents=[])
    return alternative_route(data, start, end)


class AlternativeRouteSymbolicExecutionTest(unittest.TestCase):

    def test_invalid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Path condition: [1]
        # z3 solution: start = "I", end = "0", routes = 0
        # Expected: ValueError containing "Unknown intersection"
        # Actual: ValueError: Unknown intersection: I.
        with self.assertRaisesRegex(ValueError, "Unknown intersection"):
            run(start="I", end="0", routes=0)

    def test_too_few(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Path condition: NOT [1] AND [2]
        # z3 solution: start = "I3", end = "I1", routes = 0
        # Expected: None
        # Actual: None
        result = run(start="I3", end="I1", routes=0)
        self.assertIsNone(result)

    def test_found(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Path condition: NOT [1] AND NOT [2]
        # z3 solution: start = "I3", end = "I1", routes = 2
        # Expected: {"roads": ["R2"], "score": 2.0}
        # Actual: {"roads": ["R2"], "score": 2.0}
        result = run(start="I3", end="I1", routes=2)
        self.assertEqual(result, {"roads": ["R2"], "score": 2.0})

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.routes.alternative_route
        # Expected: z3 solves all 3 path conditions, the solved inputs take 3
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 3 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(alternative_route, lambda: run(**values)))
        self.assertEqual(len(traces), 3)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
