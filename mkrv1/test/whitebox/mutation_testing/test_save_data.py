"""White-box testing, mutation testing.

Function: traffic_app.storage.save_data
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 3, killed: 3, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 3 / 3 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import sample, save_and_read
from traffic_app.storage import empty_data, save_data


MUTANTS = {
    "M1": Mutant(
        "UOI",
        save_data,
        "if not isinstance(data, dict):",
        "if isinstance(data, dict):",
    ),
    "M2": Mutant("UOI", save_data, "if folder:", "if not folder:"),
    "M3": Mutant(
        "UOI",
        save_data,
        "if not isinstance(data.get(key), list):",
        "if isinstance(data.get(key), list):",
    ),
}


class SaveDataMutationTest(unittest.TestCase):

    def test_with_folder(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI)
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "new/data.json")
        self.assertEqual(result, empty_data())
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3"]}
        self.assertEqual(
            survivors(
                mutants, lambda: save_and_read(empty_data(), "new/data.json")
            ),
            [],
        )

    def test_not_dict(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Kills: M1 (UOI)
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read(None)
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(survivors(mutants, lambda: save_and_read(None)), [])

    def test_no_list(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Kills: M1 (UOI), M3 (UOI)
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            save_and_read(sample(incidents="none"))
        mutants = {name: MUTANTS[name] for name in ["M1", "M3"]}
        self.assertEqual(
            survivors(
                mutants, lambda: save_and_read(sample(incidents="none"))
            ),
            [],
        )


if __name__ == "__main__":
    unittest.main()
