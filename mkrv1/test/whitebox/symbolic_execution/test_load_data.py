"""White-box testing, symbolic execution.

Function: traffic_app.storage.load_data
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] path is not non-empty text
    [2] the file does not exist
    [3] the file is not valid JSON
    [4] the JSON is not an object
    [5] one of the four values is not a list

Symbolic execution tree:
    [1]?
      yes:
        => path bad_path
      no:
        [2]?
          yes:
            => path no_file
          no:
            [3]?
              yes:
                => path bad_json
              no:
                [4]?
                  yes:
                    => path not_object
                  no:
                    [5]?
                      yes:
                        => path bad_list
                      no:
                        => path loaded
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


def run(path, file_exists, is_json, is_object, all_lists):
    """Build the inputs from the symbols and call the function."""
    if not path or not file_exists:
        return load_data(path)
    if not is_json:
        return load_text("{broken")
    if not is_object:
        return load_text("[]")
    return load_text("{}" if all_lists else '{"roads": 5}')


class LoadDataSymbolicExecutionTest(unittest.TestCase):

    def test_bad_path(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Path condition: [1]
        # z3 solution: path = "", file_exists = False, is_json = False,
        #   is_object = False, all_lists = False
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

    def test_no_file(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Path condition: NOT [1] AND [2]
        # z3 solution: path = "a", file_exists = False, is_json = False,
        #   is_object = False, all_lists = False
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

    def test_bad_json(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: path = "a", file_exists = True, is_json = False,
        #   is_object = False, all_lists = False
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

    def test_not_object(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: path = "a", file_exists = True, is_json = True,
        #   is_object = False, all_lists = False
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

    def test_bad_list(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND [5]
        # z3 solution: path = "a", file_exists = True, is_json = True,
        #   is_object = True, all_lists = False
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

    def test_loaded(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4] AND NOT
        #   [5]
        # z3 solution: path = "a", file_exists = True, is_json = True,
        #   is_object = True, all_lists = True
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

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Expected: z3 solves all 6 path conditions, the solved inputs take 6
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 6 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(load_data, lambda: run(**values)))
        self.assertEqual(len(traces), 6)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
