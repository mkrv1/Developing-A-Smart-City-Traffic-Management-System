"""White-box testing, concolic testing.

Function: main.main
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] show_menu raises ValueError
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
SEED = {"is_valid": True}


def run(is_valid):
    """Build the inputs from the symbols and call the function."""
    return main_session(["5"], "{}" if is_valid else "[]")


class MainConcolicTest(unittest.TestCase):

    def test_iteration_1_runs(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: main.main
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1]
        # Expected: "Goodbye." in result["output"] is True
        # Actual: "Goodbye." in result["output"] is True
        result = run(is_valid=True)
        self.assertIn("Goodbye.", result["output"])

    def test_iteration_2_cannot_start(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: main.main
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = run(is_valid=False)
        self.assertIn("Could not start: ", result["output"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: main.main
        # Expected: starting from SEED, negating and solving finds all 2 paths,
        #   and each one executes different lines
        # Actual: 2 paths, 2 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(main, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 2)


if __name__ == "__main__":
    unittest.main()
