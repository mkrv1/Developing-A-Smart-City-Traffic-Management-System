"""White-box testing, symbolic execution.

Function: traffic_app.traffic.validate_level
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] level is None
    [2] level is not text
    [3] level is empty after trimming
    [4] level is not in LEVELS

Symbolic execution tree:
    [1]?
      yes:
        => path none
      no:
        [2]?
          yes:
            => path not_text
          no:
            [3]?
              yes:
                => path empty
              no:
                [4]?
                  yes:
                    => path unknown
                  no:
                    => path valid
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


def run(is_none, is_text, level):
    """Build the inputs from the symbols and call the function."""
    if is_none:
        return validate_level(None)
    return validate_level(level if is_text else 5)


class ValidateLevelSymbolicExecutionTest(unittest.TestCase):

    def test_none(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Path condition: [1]
        # z3 solution: is_none = True, is_text = False, level = ""
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            run(is_none=True, is_text=False, level="")

    def test_not_text(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Path condition: NOT [1] AND [2]
        # z3 solution: is_none = False, is_text = False, level = ""
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            run(is_none=False, is_text=False, level="")

    def test_empty(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: is_none = False, is_text = True, level = ""
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            run(is_none=False, is_text=True, level="")

    def test_unknown(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: is_none = False, is_text = True, level = "m"
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            run(is_none=False, is_text=True, level="m")

    def test_valid(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: is_none = False, is_text = True, level = "medium"
        # Expected: "medium"
        # Actual: "medium"
        result = run(is_none=False, is_text=True, level="medium")
        self.assertEqual(result, "medium")

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(validate_level, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
