"""White-box testing, symbolic execution.

Function: traffic_app.menu.read_choice
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the text is empty after trimming
    [2] the text is not a whole number
    [3] the number is not in OPTIONS

Symbolic execution tree:
    [1]?
      yes:
        => path empty
      no:
        [2]?
          yes:
            => path not_number
          no:
            [3]?
              yes:
                => path not_option
              no:
                => path valid
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import trace_path
from traffic_app.menu import read_choice


SYMBOLS = {"text": "String"}
DOMAIN = [
    "Or(Length(text) == 0, is_word(text), is_digits(text))",
    "Length(text) <= 3",
]
CONDITIONS = {
    1: "Length(text) == 0",
    2: "Not(is_digits(text))",
    3: "Or(StrToInt(text) < 1, StrToInt(text) > 5)",
}
PATHS = {
    "empty": [1],
    "not_number": [-1, 2],
    "not_option": [-1, -2, 3],
    "valid": [-1, -2, -3],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(text):
    """Build the inputs from the symbols and call the function."""
    return read_choice(text)


class ReadChoiceSymbolicExecutionTest(unittest.TestCase):

    def test_empty(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Path condition: [1]
        # z3 solution: text = ""
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            run(text="")

    def test_not_number(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Path condition: NOT [1] AND [2]
        # z3 solution: text = "a"
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'a' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            run(text="a")

    def test_not_option(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: text = "6"
        # Expected: ValueError containing "is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "is not an option"):
            run(text="6")

    def test_valid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # z3 solution: text = "1"
        # Expected: 1
        # Actual: 1
        result = run(text="1")
        self.assertEqual(result, 1)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Expected: z3 solves all 4 path conditions, the solved inputs take 4
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 4 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(read_choice, lambda: run(**values)))
        self.assertEqual(len(traces), 4)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
