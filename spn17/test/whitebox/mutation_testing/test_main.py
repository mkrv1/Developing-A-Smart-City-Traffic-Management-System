"""White-box testing, mutation testing.

Function: main.main
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 1, killed: 1, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 1 / 1 = 100%.
"""

import unittest

from main import main
from mutation_tools import Mutant, survivors
from testing_helpers import main_session


MUTANTS = {
    "M1": Mutant(
        "SVR",
        main,
        'print(f"Could not start: {error}")',
        'print(f"Could not start: {main}")',
    ),
}


class MainMutationTest(unittest.TestCase):

    def test_cannot_start(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: main.main
        # Kills: M1 (SVR)
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = main_session([], "5")
        self.assertIn("Could not start: ", result["output"])
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(survivors(mutants, lambda: main_session([], "5")), [])


if __name__ == "__main__":
    unittest.main()
