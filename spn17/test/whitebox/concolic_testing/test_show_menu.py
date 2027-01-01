"""White-box testing, concolic testing.

Function: traffic_app.menu.show_menu
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] the working file exists
    [2] the working file is not valid
    [3] the first choice is invalid or its feature raises ValueError
    [4] the first choice is 5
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
SEED = {"file_exists": True, "is_valid": True, "choice": 3}


def run(file_exists, is_valid, choice):
    """Build the inputs from the symbols and call the function."""
    saved = None
    if file_exists:
        saved = "{}" if is_valid else "[]"
    answers = ["5"] if choice == 5 else [str(choice), "5"]
    return menu_session(answers, saved)


class ShowMenuConcolicTest(unittest.TestCase):

    def test_iteration_1_existing_option(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Seed input: the concrete input that starts the search
        # Path condition: [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # Expected: "City traffic: no roads" in result["output"] is True
        # Actual: "City traffic: no roads" in result["output"] is True
        result = run(file_exists=True, is_valid=True, choice=3)
        self.assertIn("City traffic: no roads", result["output"])

    def test_iteration_2_existing_exit(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # From iteration 1: keep [1] AND NOT [2] AND NOT [3], negate [4] and
        #   solve
        # Path condition: [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: result["saved"]["roads"] is []
        # Actual: result["saved"]["roads"] is []
        result = run(file_exists=True, is_valid=True, choice=5)
        self.assertEqual(result["saved"]["roads"], [])

    def test_iteration_3_existing_error(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # From iteration 1: keep [1] AND NOT [2], negate [3] and solve
        # Path condition: [1] AND NOT [2] AND [3]
        # Expected: "is not an option" in result["output"] is True
        # Actual: "is not an option" in result["output"] is True
        result = run(file_exists=True, is_valid=True, choice=-1)
        self.assertIn("is not an option", result["output"])

    def test_iteration_4_damaged(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # From iteration 1: keep [1], negate [2] and solve
        # Path condition: [1] AND [2]
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: /tmp/tmpciy85m7i/traffic_data.json must contain a
        #   JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            run(file_exists=True, is_valid=False, choice=3)

    def test_iteration_5_new_exit(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # From iteration 1: negate [1] and solve
        # Path condition: NOT [1] AND NOT [3] AND [4]
        # Expected: len(result["saved"]["roads"]) is 7
        # Actual: len(result["saved"]["roads"]) is 7
        result = run(file_exists=False, is_valid=False, choice=5)
        self.assertEqual(len(result["saved"]["roads"]), 7)

    def test_iteration_6_new_error(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # From iteration 2: negate [1] and solve
        # Path condition: NOT [1] AND [3]
        # Expected: "is not an option" in result["output"] is True
        # Actual: "is not an option" in result["output"] is True
        result = run(file_exists=False, is_valid=False, choice=-9)
        self.assertIn("is not an option", result["output"])

    def test_iteration_7_new_option(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # From iteration 5: keep NOT [1] AND NOT [3], negate [4] and solve
        # Path condition: NOT [1] AND NOT [3] AND NOT [4]
        # Expected: "City traffic: moderate" in result["output"] is True
        # Actual: "City traffic: moderate" in result["output"] is True
        result = run(file_exists=False, is_valid=False, choice=3)
        self.assertIn("City traffic: moderate", result["output"])

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Expected: starting from SEED, negating and solving finds all 7 paths,
        #   and each one executes different lines
        # Actual: 7 paths, 7 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(show_menu, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 7)


if __name__ == "__main__":
    unittest.main()
