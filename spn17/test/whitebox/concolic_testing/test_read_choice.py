"""White-box testing, concolic testing.

Function: traffic_app.menu.read_choice
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the text is empty after trimming
    [2] the text is not a whole number
    [3] the number is not in OPTIONS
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
SEED = {"text": "1"}


def run(text):
    """Build the inputs from the symbols and call the function."""
    return read_choice(text)


class ReadChoiceConcolicTest(unittest.TestCase):

    def test_iteration_1_valid(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3]
        # Expected: 1
        # Actual: 1
        result = run(text="1")
        self.assertEqual(result, 1)

    def test_iteration_2_not_option(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "is not an option"):
            run(text="6")

    def test_iteration_3_not_number(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'a' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            run(text="a")

    def test_iteration_4_empty(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            run(text="")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Expected: starting from SEED, negating and solving finds all 4 paths,
        #   and each one executes different lines
        # Actual: 4 paths, 4 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(read_choice, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 4)


if __name__ == "__main__":
    unittest.main()
