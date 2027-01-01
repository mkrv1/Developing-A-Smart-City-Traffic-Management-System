"""White-box testing, concolic testing.

Function: traffic_app.traffic.validate_level
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] level is None
    [2] level is not text
    [3] level is empty after trimming
    [4] level is not in LEVELS
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import trace_path
from traffic_app.traffic import validate_level


SYMBOLS = {"is_none": "Bool", "is_text": "Bool", "level": "String"}
DOMAIN = ["Or(Length(level) == 0, is_word(level))"]
CONDITIONS = {
    1: "is_none",
    2: "Not(is_text)",
    3: "Length(level) == 0",
    4: 'Not(one_of(level, "low", "medium", "high"))',
}
PATHS = {
    "none": [1],
    "not_text": [-1, 2],
    "empty": [-1, -2, 3],
    "unknown": [-1, -2, -3, 4],
    "valid": [-1, -2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {"is_none": False, "is_text": True, "level": "medium"}


def run(is_none, is_text, level):
    """Build the inputs from the symbols and call the function."""
    if is_none:
        return validate_level(None)
    return validate_level(level if is_text else 5)


class ValidateLevelConcolicTest(unittest.TestCase):

    def test_iteration_1_valid(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # Expected: "medium"
        # Actual: "medium"
        result = run(is_none=False, is_text=True, level="medium")
        self.assertEqual(result, "medium")

    def test_iteration_2_unknown(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(is_none=False, is_text=True, level="m")

    def test_iteration_3_empty(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            run(is_none=False, is_text=True, level="")

    def test_iteration_4_not_text(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            run(is_none=False, is_text=False, level="")

    def test_iteration_5_none(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            run(is_none=True, is_text=False, level="")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(validate_level, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()
