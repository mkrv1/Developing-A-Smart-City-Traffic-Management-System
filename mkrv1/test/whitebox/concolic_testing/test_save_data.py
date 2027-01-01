"""White-box testing, concolic testing.

Function: traffic_app.storage.save_data
Tool: z3, unittest, coverage.py

Run a concrete input, record its path condition, negate one condition, solve
for a new input and repeat until there is no new path.

Conditions:
    [1] path is not non-empty text
    [2] data is not a dict
    [3] one of the four lists is missing
    [4] the path has a folder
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
SEED = {
    "path": "a",
    "is_dict": True,
    "has_all_lists": True,
    "has_folder": False,
}


def run(path, is_dict, has_all_lists, has_folder):
    """Build the inputs from the symbols and call the function."""
    data = empty_data()
    if not has_all_lists:
        del data["incidents"]
    if path and has_folder:
        path = "new_folder/" + path
    return save_and_read(data if is_dict else [], path)


class SaveDataConcolicTest(unittest.TestCase):

    def test_iteration_1_no_folder(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Seed input: the concrete input that starts the search
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND NOT [4]
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run(
            path="a", is_dict=True, has_all_lists=True, has_folder=False
        )
        self.assertEqual(result, empty_data())

    def test_iteration_2_with_folder(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # From iteration 1: keep NOT [1] AND NOT [2] AND NOT [3], negate [4]
        #   and solve
        # Path condition: NOT [1] AND NOT [2] AND NOT [3] AND [4]
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = run(
            path="a", is_dict=True, has_all_lists=True, has_folder=True
        )
        self.assertEqual(result, empty_data())

    def test_iteration_3_no_list(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # From iteration 1: keep NOT [1] AND NOT [2], negate [3] and solve
        # Path condition: NOT [1] AND NOT [2] AND [3]
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            run(path="a", is_dict=True, has_all_lists=False, has_folder=False)

    def test_iteration_4_not_dict(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # From iteration 1: keep NOT [1], negate [2] and solve
        # Path condition: NOT [1] AND [2]
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            run(path="a", is_dict=False, has_all_lists=False, has_folder=False)

    def test_iteration_5_bad_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # From iteration 1: negate [1] and solve
        # Path condition: [1]
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            run(path="", is_dict=False, has_all_lists=False, has_folder=False)

    @unittest.skipIf(z3 is None, "z3-solver is not installed")
    def test_z3_explores_every_path(self):
        # Technique: concolic testing
        # Tool: z3, unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Expected: starting from SEED, negating and solving finds all 5 paths,
        #   and each one executes different lines
        # Actual: 5 paths, 5 different traces
        explored = MODEL.explore(SEED)
        self.assertEqual(set(explored), set(PATHS))
        traces = {
            trace_path(save_data, lambda: run(**values))
            for values in explored.values()
        }
        self.assertEqual(len(traces), 5)


if __name__ == "__main__":
    unittest.main()
