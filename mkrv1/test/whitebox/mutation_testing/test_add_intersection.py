"""White-box testing, mutation testing.

Function: traffic_app.roads.add_intersection
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 5, killed: 5, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 5 / 5 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.roads import _is_text, add_intersection


MUTANTS = {
    "M1": Mutant(
        "UOI",
        add_intersection,
        "if not _is_text(intersection_id):",
        "if _is_text(intersection_id):",
    ),
    "M2": Mutant(
        "UOI", add_intersection, "if not _is_text(name):", "if _is_text(name):"
    ),
    "M3": Mutant(
        "UOI",
        add_intersection,
        "if _intersection_exists(data, intersection_id):",
        "if not _intersection_exists(data, intersection_id):",
    ),
    "M4": Mutant(
        "COR",
        _is_text,
        'return isinstance(value, str) and value.strip() != ""',
        'return isinstance(value, str) or value.strip() != ""',
    ),
    "M5": Mutant(
        "ROR",
        _is_text,
        'return isinstance(value, str) and value.strip() != ""',
        'return isinstance(value, str) and value.strip() == ""',
    ),
}


class AddIntersectionMutationTest(unittest.TestCase):

    def test_invalid_name(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Kills: M1 (UOI), M2 (UOI), M4 (COR), M5 (ROR)
        data = sample()
        # Expected: ValueError containing "name must be"
        # Actual: ValueError: Intersection name must be non-empty text.
        with self.assertRaisesRegex(ValueError, "name must be"):
            add_intersection(data, "I6", "")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M4", "M5"]}
        self.assertEqual(
            survivors(mutants, lambda: add_intersection(sample(), "I6", "")),
            [],
        )

    def test_duplicate(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Kills: M3 (UOI)
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Intersection I5 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            add_intersection(data, "I5", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M3"]}
        self.assertEqual(
            survivors(
                mutants, lambda: add_intersection(sample(), "I5", "Park")
            ),
            [],
        )

    def test_added(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M5 (ROR)
        data = sample()
        # Expected: {"id": "I6", "name": "Park"}
        # Actual: {"id": "I6", "name": "Park"}
        result = add_intersection(data, "I6", "Park")
        self.assertEqual(result, {"id": "I6", "name": "Park"})
        self.assertEqual(data["intersections"][-1], result)
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M5"]}
        self.assertEqual(
            survivors(
                mutants, lambda: add_intersection(sample(), "I6", "Park")
            ),
            [],
        )

    def test_invalid_id(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.add_intersection
        # Kills: M1 (UOI), M4 (COR), M5 (ROR)
        data = sample()
        # Expected: ValueError containing "ID must be"
        # Actual: ValueError: Intersection ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "ID must be"):
            add_intersection(data, " ", "Park")
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M4", "M5"]}
        self.assertEqual(
            survivors(
                mutants, lambda: add_intersection(sample(), " ", "Park")
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()
