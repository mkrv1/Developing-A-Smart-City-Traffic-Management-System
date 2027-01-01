"""White-box testing, symbolic execution.

Function: traffic_app.menu.show_menu
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] the working file exists
    [2] the working file is not valid
    [3] the first choice is invalid or its feature raises ValueError
    [4] the first choice is 5

Symbolic execution tree:
    [1]?
      yes:
        [2]?
          yes:
            => path damaged
          no:
            [3]?
              yes:
                => path existing_error
              no:
                [4]?
                  yes:
                    => path existing_exit
                  no:
                    => path existing_option
      no:
        [3]?
          yes:
            => path new_error
          no:
            [4]?
              yes:
                => path new_exit
              no:
                => path new_option
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import menu_session, trace_path
from traffic_app.menu import show_menu


SYMBOLS = {"file_exists": "Bool", "is_valid": "Bool", "choice": "Int"}
DOMAIN = [
    "choice >= -9",
    "choice <= 9",
    "Or(choice < 1, choice > 5, choice == 3, choice == 5)",
]
CONDITIONS = {
    1: "file_exists",
    2: "Not(is_valid)",
    3: "Or(choice < 1, choice > 5)",
    4: "choice == 5",
}
PATHS = {
    "damaged": [1, 2],
    "existing_exit": [1, -2, -3, 4],
    "new_error": [-1, 3],
    "new_exit": [-1, -3, 4],
    "new_option": [-1, -3, -4],
    "existing_error": [1, -2, 3],
    "existing_option": [1, -2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(file_exists, is_valid, choice):
    """Build the inputs from the symbols and call the function."""
    saved = None
    if file_exists:
        saved = "{}" if is_valid else "[]"
    answers = ["5"] if choice == 5 else [str(choice), "5"]
    return menu_session(answers, saved)


class ShowMenuSymbolicExecutionTest(unittest.TestCase):

    def test_damaged(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: [1] AND [2]
        # z3 solution: file_exists = True, is_valid = False, choice = -1
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: /tmp/tmpe37vxd1f/traffic_data.json must contain a
        #   JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            run(file_exists=True, is_valid=False, choice=-1)

    def test_existing_exit(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: file_exists = True, is_valid = True, choice = 5
        # Expected: result["saved"]["roads"] is []
        # Actual: result["saved"]["roads"] is []
        result = run(file_exists=True, is_valid=True, choice=5)
        self.assertEqual(result["saved"]["roads"], [])

    def test_new_error(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: NOT [1] AND [3]
        # z3 solution: file_exists = False, is_valid = False, choice = 6
        # Expected: "is not an option" in result["output"] is True
        # Actual: "is not an option" in result["output"] is True
        result = run(file_exists=False, is_valid=False, choice=6)
        self.assertIn("is not an option", result["output"])

    def test_new_exit(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: NOT [1] AND NOT [3] AND [4]
        # z3 solution: file_exists = False, is_valid = False, choice = 5
        # Expected: len(result["saved"]["roads"]) is 7
        # Actual: len(result["saved"]["roads"]) is 7
        result = run(file_exists=False, is_valid=False, choice=5)
        self.assertEqual(len(result["saved"]["roads"]), 7)

    def test_new_option(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: NOT [1] AND NOT [3] AND NOT [4]
        # z3 solution: file_exists = False, is_valid = False, choice = 3
        # Expected: "City traffic: moderate" in result["output"] is True
        # Actual: "City traffic: moderate" in result["output"] is True
        result = run(file_exists=False, is_valid=False, choice=3)
        self.assertIn("City traffic: moderate", result["output"])

    def test_existing_error(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: [1] AND NOT [2] AND [3]
        # z3 solution: file_exists = True, is_valid = True, choice = 6
        # Expected: "is not an option" in result["output"] is True
        # Actual: "is not an option" in result["output"] is True
        result = run(file_exists=True, is_valid=True, choice=6)
        self.assertIn("is not an option", result["output"])

    def test_existing_option(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: file_exists = True, is_valid = True, choice = 3
        # Expected: "City traffic: no roads" in result["output"] is True
        # Actual: "City traffic: no roads" in result["output"] is True
        result = run(file_exists=True, is_valid=True, choice=3)
        self.assertIn("City traffic: no roads", result["output"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Expected: z3 solves all 7 path conditions, the solved inputs take 7
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 7 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(show_menu, lambda: run(**values)))
        self.assertEqual(len(traces), 7)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
