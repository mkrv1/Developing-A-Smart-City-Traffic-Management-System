"""White-box testing, mutation testing.

Function: traffic_app.menu.show_menu
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 2, killed: 2, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 2 / 2 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import menu_session
from traffic_app.menu import show_menu


MUTANTS = {
    "M1": Mutant(
        "UOI",
        show_menu,
        "if os.path.exists(DATA_PATH):",
        "if not os.path.exists(DATA_PATH):",
    ),
    "M2": Mutant("ROR", show_menu, "while choice != 5:", "while choice == 5:"),
}


class ShowMenuMutationTest(unittest.TestCase):

    def test_damaged(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Kills: M1 (UOI), M2 (ROR)
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: /tmp/tmpf28egqg1/traffic_data.json must contain a
        #   JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            menu_session(["5"], "[]")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(mutants, lambda: menu_session(["5"], "[]")), []
        )

    def test_new_error(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.show_menu
        # Kills: M1 (UOI), M2 (ROR)
        # Expected: "Error: 7 is not an option" in result["output"] is True
        # Actual: "Error: 7 is not an option" in result["output"] is True
        result = menu_session(["7", "5"])
        self.assertIn("Error: 7 is not an option", result["output"])
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(
            survivors(mutants, lambda: menu_session(["7", "5"])), []
        )


if __name__ == "__main__":
    unittest.main()
