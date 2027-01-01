"""White-box testing, symbolic execution.

Function: traffic_app.storage.empty_data
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    none

Symbolic execution tree:
    => path only_path
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import trace_path
from traffic_app.storage import empty_data


SYMBOLS = {}
DOMAIN = []
CONDITIONS = {}
PATHS = {
    "only_path": [],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run():
    """Build the inputs from the symbols and call the function."""
    return empty_data()


class EmptyDataSymbolicExecutionTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Path condition: true (there are no conditions)
        # z3 solution: no symbols to solve
        # Expected: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run()
        self.assertEqual(
            result,
            {"intersections": [], "roads": [], "traffic": [], "incidents": []},
        )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Expected: z3 solves all 1 path conditions, the solved inputs take 1
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 1 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(empty_data, lambda: run(**values)))
        self.assertEqual(len(traces), 1)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
