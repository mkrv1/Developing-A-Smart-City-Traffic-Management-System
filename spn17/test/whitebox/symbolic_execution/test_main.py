"""White-box testing, symbolic execution.

Function: main.main
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] show_menu raises ValueError

Symbolic execution tree:
    [1]?
      yes:
        => path cannot_start
      no:
        => path runs
"""

import unittest

from main import main
from symbolic_tools import SymbolicModel, z3
from testing_helpers import main_session, trace_path


SYMBOLS = {"is_valid": "Bool"}
DOMAIN = []
CONDITIONS = {
    1: "Not(is_valid)",
}
PATHS = {
    "cannot_start": [1],
    "runs": [-1],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(is_valid):
    """Build the inputs from the symbols and call the function."""
    return main_session(["5"], "{}" if is_valid else "[]")


class MainSymbolicExecutionTest(unittest.TestCase):

    def test_cannot_start(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: main.main
        # Path condition: [1]
        # z3 solution: is_valid = False
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = run(is_valid=False)
        self.assertIn("Could not start: ", result["output"])

    def test_runs(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: main.main
        # Path condition: NOT [1]
        # z3 solution: is_valid = True
        # Expected: "Goodbye." in result["output"] is True
        # Actual: "Goodbye." in result["output"] is True
        result = run(is_valid=True)
        self.assertIn("Goodbye.", result["output"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: main.main
        # Expected: z3 solves all 2 path conditions, the solved inputs take 2
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 2 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(main, lambda: run(**values)))
        self.assertEqual(len(traces), 2)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
