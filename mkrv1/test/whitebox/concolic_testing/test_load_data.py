"""White-box testing, concolic testing.

Function: traffic_app.storage.load_data
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] path is not non-empty text
    [2] the file does not exist
    [3] the file is not valid JSON
    [4] the JSON is not an object
    [5] one of the four values is not a list
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import load_text, trace_path
from traffic_app.storage import empty_data, load_data


SYMBOLS = {
    "path": "String",
    "file_exists": "Bool",
    "is_json": "Bool",
    "is_object": "Bool",
    "all_lists": "Bool",
}
DOMAIN = ["Or(Length(path) == 0, is_word(path))"]
CONDITIONS = {
    1: "Length(path) == 0",
    2: "Not(file_exists)",
    3: "Not(is_json)",
    4: "Not(is_object)",
    5: "Not(all_lists)",
}
PATHS = {
    "bad_path": [1],
    "no_file": [-1, 2],
    "bad_json": [-1, -2, 3],
    "not_object": [-1, -2, -3, 4],
    "bad_list": [-1, -2, -3, -4, 5],
    "loaded": [-1, -2, -3, -4, -5],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)
SEED = {
    "path": "a",
    "file_exists": True,
    "is_json": True,
    "is_object": True,
    "all_lists": True,
}


def run(path, file_exists, is_json, is_object, all_lists):
    """Build the inputs from the symbols and call the function."""
    if not path or not file_exists:
        return load_data(path)
    if not is_json:
        return load_text("{broken")
    if not is_object:
        return load_text("[]")
    return load_text("{}" if all_lists else '{"roads": 5}')


class LoadDataConcolicTest(unittest.TestCase):

    def test_iteration_1_loaded(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run(
            path="a",
            file_exists=True,
            is_json=True,
            is_object=True,
            all_lists=True,
        )
        self.assertEqual(result, empty_data())

    def test_iteration_2_bad_list(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3] AND NOT [4],
        #   negate [5] and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # Expected: ValueError containing "'roads' in .* must be a list"
        # Actual: ValueError: 'roads' in <temporary file> must be a list.
        with self.assertRaisesRegex(
            ValueError, "'roads' in .* must be a list"
        ):
            run(
                path="a",
                file_exists=True,
                is_json=True,
                is_object=True,
                all_lists=False,
            )

    def test_iteration_3_not_object(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            run(
                path="a",
                file_exists=True,
                is_json=True,
                is_object=False,
                all_lists=False,
            )

    def test_iteration_4_bad_json(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   property name enclosed in double quotes: line 1 column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            run(
                path="a",
                file_exists=True,
                is_json=False,
                is_object=False,
                all_lists=False,
            )

    def test_iteration_5_no_file(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run(
            path="a",
            file_exists=False,
            is_json=False,
            is_object=False,
            all_lists=False,
        )
        self.assertEqual(result, empty_data())

    def test_iteration_6_bad_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            run(
                path="",
                file_exists=False,
                is_json=False,
                is_object=False,
                all_lists=False,
            )

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Expected: starting from SEED, negating and solving finds all 6 paths,
        #   and each one executes different lines
        # Actual: 6 paths, 6 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(load_data, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 6)


if __name__ == "__main__":
    unittest.main()
