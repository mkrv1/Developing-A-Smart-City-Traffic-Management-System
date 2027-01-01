"""White-box testing, mutation testing.

Function: traffic_app.traffic.validate_level
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 4, killed: 4, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 4 / 4 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from traffic_app.traffic import validate_level


MUTANTS = {
    "M1": Mutant(
        "UOI",
        validate_level,
        "if not isinstance(level, str):",
        "if isinstance(level, str):",
    ),
    "M2": Mutant("UOI", validate_level, "if not cleaned:", "if cleaned:"),
    "M3": Mutant(
        "ROR", validate_level, "if level is None:", "if level is not None:"
    ),
    "M4": Mutant(
        "ROR",
        validate_level,
        "if cleaned not in LEVELS:",
        "if cleaned in LEVELS:",
    ),
}


class ValidateLevelMutationTest(unittest.TestCase):

    def test_unknown(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Kills: M1 (UOI), M2 (UOI), M3 (ROR), M4 (ROR)
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("lowest")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_level("lowest")), []
        )

    def test_none(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Kills: M3 (ROR)
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            validate_level(None)
        mutants = {name: MUTANTS[name] for name in ["M3"]}
        self.assertEqual(survivors(mutants, lambda: validate_level(None)), [])

    def test_not_text(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Kills: M1 (UOI), M3 (ROR)
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_level(["low"])
        mutants = {name: MUTANTS[name] for name in ["M1", "M3"]}
        self.assertEqual(
            survivors(mutants, lambda: validate_level(["low"])), []
        )

    def test_empty(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Kills: M1 (UOI), M2 (UOI), M3 (ROR)
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level(" ")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3"]}
        self.assertEqual(survivors(mutants, lambda: validate_level(" ")), [])

    def test_valid(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Kills: M1 (UOI), M2 (UOI), M3 (ROR), M4 (ROR)
        # Expected: "low"
        # Actual: "low"
        result = validate_level("Low")
        self.assertEqual(result, "low")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(survivors(mutants, lambda: validate_level("Low")), [])


if __name__ == "__main__":
    unittest.main()
