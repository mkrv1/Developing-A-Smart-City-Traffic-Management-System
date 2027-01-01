"""White-box testing, mutation testing.

Function: traffic_app.menu.read_choice
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 2, killed: 2, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 2 / 2 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from traffic_app.menu import read_choice


MUTANTS = {
    "M1": Mutant("UOI", read_choice, "if not cleaned:", "if cleaned:"),
    "M2": Mutant(
        "ROR",
        read_choice,
        "if choice not in OPTIONS:",
        "if choice in OPTIONS:",
    ),
}


class ReadChoiceMutationTest(unittest.TestCase):

    def test_not_option(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Kills: M1 (UOI), M2 (ROR)
        # Expected: ValueError containing "42 is not an option"
        # Actual: ValueError: 42 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "42 is not an option"):
            read_choice("42")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(survivors(mutants, lambda: read_choice("42")), [])

    def test_empty(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Kills: M1 (UOI)
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("\t")
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(survivors(mutants, lambda: read_choice("\t")), [])

    def test_not_number(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Kills: M1 (UOI)
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'two' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("two")
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(survivors(mutants, lambda: read_choice("two")), [])

    def test_valid(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Kills: M1 (UOI), M2 (ROR)
        # Expected: 2
        # Actual: 2
        result = read_choice("2")
        self.assertEqual(result, 2)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2"]}
        self.assertEqual(survivors(mutants, lambda: read_choice("2")), [])


if __name__ == "__main__":
    unittest.main()
