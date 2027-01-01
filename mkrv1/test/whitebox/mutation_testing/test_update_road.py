"""White-box testing, mutation testing.

Function: traffic_app.roads.update_road
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 6, killed: 6, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 6 / 6 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample
from traffic_app.roads import update_road


MUTANTS = {
    "M1": Mutant("UOI", update_road, "if unknown:", "if not unknown:"),
    "M2": Mutant(
        "ROR", update_road, "if road is None:", "if road is not None:"
    ),
    "M3": Mutant(
        "COR",
        update_road,
        "if not isinstance(changes, dict) or not changes:",
        "if not isinstance(changes, dict) and not changes:",
    ),
    "M4": Mutant(
        "ROR", update_road, 'if "id" in changes:', 'if "id" not in changes:'
    ),
    "M5": Mutant(
        "ROR",
        update_road,
        "unknown = [field for field in changes if field not in UPDATABLE_FIELDS]",
        "unknown = [field for field in changes if field in UPDATABLE_FIELDS]",
    ),
    "M6": Mutant(
        "ROR",
        update_road,
        'other for other in data.get("roads", []) if other["id"] != road_id',
        'other for other in data.get("roads", []) if other["id"] == road_id',
    ),
}


class UpdateRoadMutationTest(unittest.TestCase):

    def test_updated(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Kills: M1 (UOI), M2 (ROR), M4 (ROR), M5 (ROR), M6 (ROR)
        data = sample()
        # Expected: result["distance"] is 2
        # Actual: result["distance"] is 2
        result = update_road(data, "R2", {"distance": 2})
        self.assertEqual(result["distance"], 2)
        self.assertEqual(data["roads"][1]["distance"], 2)
        mutants = {
            name: MUTANTS[name] for name in ["M1", "M2", "M4", "M5", "M6"]
        }
        self.assertEqual(
            survivors(
                mutants, lambda: update_road(sample(), "R2", {"distance": 2})
            ),
            [],
        )

    def test_empty_changes(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Kills: M3 (COR)
        data = sample()
        # Expected: ValueError containing "non-empty dictionary"
        # Actual: ValueError: Changes must be a non-empty dictionary.
        with self.assertRaisesRegex(ValueError, "non-empty dictionary"):
            update_road(data, "R1", {})
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M3"]}
        self.assertEqual(
            survivors(mutants, lambda: update_road(sample(), "R1", {})), []
        )

    def test_no_road(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Kills: M2 (ROR)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            update_road(data, "R8", {"distance": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2"]}
        self.assertEqual(
            survivors(
                mutants, lambda: update_road(sample(), "R8", {"distance": 2})
            ),
            [],
        )

    def test_has_id(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Kills: M2 (ROR), M4 (ROR)
        data = sample()
        # Expected: ValueError containing "cannot be changed"
        # Actual: ValueError: A road's ID cannot be changed.
        with self.assertRaisesRegex(ValueError, "cannot be changed"):
            update_road(data, "R2", {"id": "R2"})
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M2", "M4"]}
        self.assertEqual(
            survivors(
                mutants, lambda: update_road(sample(), "R2", {"id": "R2"})
            ),
            [],
        )

    def test_unknown(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.roads.update_road
        # Kills: M1 (UOI), M2 (ROR), M4 (ROR), M5 (ROR)
        data = sample()
        # Expected: ValueError containing "Unknown road field: lanes"
        # Actual: ValueError: Unknown road field: lanes.
        with self.assertRaisesRegex(ValueError, "Unknown road field: lanes"):
            update_road(data, "R2", {"lanes": 2})
        # Nothing was changed.
        self.assertEqual(data, sample())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M4", "M5"]}
        self.assertEqual(
            survivors(
                mutants, lambda: update_road(sample(), "R2", {"lanes": 2})
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()
