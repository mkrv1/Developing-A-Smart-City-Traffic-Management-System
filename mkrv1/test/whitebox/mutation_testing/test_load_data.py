"""White-box testing, mutation testing.

Function: traffic_app.storage.load_data
Tool: mutation_tools.py, unittest, coverage.py

Mutants: 4, killed: 4, equivalent: 0. Mutation score = killed / (mutants -
equivalent) = 4 / 4 = 100%.
"""

import unittest

from mutation_tools import Mutant, survivors
from testing_helpers import load_text
from traffic_app.storage import _check_path, empty_data, load_data


MUTANTS = {
    "M1": Mutant(
        "UOI",
        load_data,
        "if not os.path.exists(path):",
        "if os.path.exists(path):",
    ),
    "M2": Mutant(
        "UOI",
        load_data,
        "if not isinstance(data, dict):",
        "if isinstance(data, dict):",
    ),
    "M3": Mutant(
        "UOI",
        load_data,
        "if not isinstance(value, list):",
        "if isinstance(value, list):",
    ),
    "M4": Mutant(
        "COR",
        _check_path,
        "if not isinstance(path, str) or not path.strip():",
        "if not isinstance(path, str) and not path.strip():",
    ),
}


class LoadDataMutationTest(unittest.TestCase):

    def test_bad_json(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (COR)
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   property name enclosed in double quotes: line 1 column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("{")
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(survivors(mutants, lambda: load_text("{")), [])

    def test_bad_list(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (COR)
        # Expected: ValueError containing "'intersections' in .* must be a
        #   list"
        # Actual: ValueError: 'intersections' in <temporary file> must be a
        #   list.
        with self.assertRaisesRegex(
            ValueError, "'intersections' in .* must be a list"
        ):
            load_text('{"intersections": null}')
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(
            survivors(mutants, lambda: load_text('{"intersections": null}')),
            [],
        )

    def test_bad_path(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Kills: M4 (COR)
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data(" ")
        mutants = {name: MUTANTS[name] for name in ["M4"]}
        self.assertEqual(survivors(mutants, lambda: load_data(" ")), [])

    def test_no_file(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Kills: M1 (UOI)
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("missing_file.json")
        self.assertEqual(result, empty_data())
        mutants = {name: MUTANTS[name] for name in ["M1"]}
        self.assertEqual(
            survivors(mutants, lambda: load_data("missing_file.json")), []
        )

    def test_not_object(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Kills: M1 (UOI), M2 (UOI), M3 (UOI), M4 (COR)
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            load_text('"text"')
        mutants = {name: MUTANTS[name] for name in ["M1", "M2", "M3", "M4"]}
        self.assertEqual(survivors(mutants, lambda: load_text('"text"')), [])

    def test_loaded(self):
        # Technique: mutation testing
        # Tool: mutation_tools.py, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Kills: M2 (UOI), M3 (UOI)
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_text("{}")
        self.assertEqual(result, empty_data())
        mutants = {name: MUTANTS[name] for name in ["M2", "M3"]}
        self.assertEqual(survivors(mutants, lambda: load_text("{}")), [])


if __name__ == "__main__":
    unittest.main()
