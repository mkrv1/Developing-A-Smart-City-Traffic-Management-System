"""White-box testing, symbolic execution.

Function: traffic_app.storage.save_data
Tool: z3, unittest, coverage.py

The inputs are symbols. SYMBOLS gives their types, DOMAIN their bounds and
CONDITIONS the numbered conditions of the function. Loops are bounded to the
few passes shown.

Conditions:
    [1] path is not non-empty text
    [2] data is not a dict
    [3] one of the four lists is missing
    [4] the path has a folder

Symbolic execution tree:
    [1]?
      yes:
        => path bad_path
      no:
        [2]?
          yes:
            => path not_dict
          no:
            [3]?
              yes:
                => path no_list
              no:
                [4]?
                  yes:
                    => path with_folder
                  no:
                    => path no_folder
"""

import unittest

from symbolic_tools import SymbolicModel, z3
from testing_helpers import save_and_read, trace_path
from traffic_app.storage import empty_data, save_data


SYMBOLS = {
    "path": "String",
    "is_dict": "Bool",
    "has_all_lists": "Bool",
    "has_folder": "Bool",
}
DOMAIN = ["Or(Length(path) == 0, is_word(path))"]
CONDITIONS = {
    1: "Length(path) == 0",
    2: "Not(is_dict)",
    3: "Not(has_all_lists)",
    4: "has_folder",
}
PATHS = {
    "bad_path": [1],
    "not_dict": [-1, 2],
    "no_list": [-1, -2, 3],
    "with_folder": [-1, -2, -3, 4],
    "no_folder": [-1, -2, -3, -4],
}
MODEL = SymbolicModel(SYMBOLS, DOMAIN, CONDITIONS, PATHS)


def run(path, is_dict, has_all_lists, has_folder):
    """Build the inputs from the symbols and call the function."""
    data = empty_data()
    if not has_all_lists:
        del data["incidents"]
    if path and has_folder:
        path = "new_folder/" + path
    return save_and_read(data if is_dict else [], path)


class SaveDataSymbolicExecutionTest(unittest.TestCase):

    def test_bad_path(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Path condition: [1]
        # z3 solution: path = "", is_dict = False, has_all_lists = False,
        #   has_folder = False
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            run(path="", is_dict=False, has_all_lists=False, has_folder=False)

    def test_not_dict(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Path condition: NOT [1] AND [2]
        # z3 solution: path = "a", is_dict = False, has_all_lists = False,
        #   has_folder = False
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            run(path="a", is_dict=False, has_all_lists=False, has_folder=False)

    def test_no_list(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # z3 solution: path = "a", is_dict = True, has_all_lists = False,
        #   has_folder = False
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            run(path="a", is_dict=True, has_all_lists=False, has_folder=False)

    def test_with_folder(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # z3 solution: path = "a", is_dict = True, has_all_lists = True,
        #   has_folder = True
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run(
            path="a", is_dict=True, has_all_lists=True, has_folder=True
        )
        self.assertEqual(result, empty_data())

    def test_no_folder(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # z3 solution: path = "a", is_dict = True, has_all_lists = True,
        #   has_folder = False
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run(
            path="a", is_dict=True, has_all_lists=True, has_folder=False
        )
        self.assertEqual(result, empty_data())

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_solves_every_path_condition(self):
        # Technique: symbolic execution
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Expected: z3 solves all 5 path conditions, the solved inputs take 5
        #   different paths, and z3 proves that every branch outside the tree
        #   is infeasible
        # Actual: 5 different paths, no missing branches
        traces = set()
        for literals in PATHS.values():
            values = MODEL.solve(literals)
            traces.add(trace_path(save_data, lambda: run(**values)))
        self.assertEqual(len(traces), 5)
        self.assertEqual(MODEL.missing_branches(), [])


if __name__ == "__main__":
    unittest.main()
