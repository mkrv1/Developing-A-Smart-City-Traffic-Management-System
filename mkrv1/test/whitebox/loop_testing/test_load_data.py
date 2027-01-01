"""White-box testing, loop testing.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

Loop under test: for key in LIST_KEYS, n = 4 lists; it stops at the first value
that is not a list.
"""

import unittest

from testing_helpers import load_text
from traffic_app.storage import empty_data, load_data


class LoadDataLoopTest(unittest.TestCase):

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Passes through the loop: 1
        # Expected: ValueError containing "'intersections' in"
        # Actual: ValueError: 'intersections' in <temporary file> must be a
        #   list.
        with self.assertRaisesRegex(ValueError, "'intersections' in"):
            load_text('{"intersections": 1}')

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Passes through the loop: 2
        # Expected: ValueError containing "'roads' in"
        # Actual: ValueError: 'roads' in <temporary file> must be a list.
        with self.assertRaisesRegex(ValueError, "'roads' in"):
            load_text('{"roads": 1}')

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Passes through the loop: n - 1 = 3
        # Expected: ValueError containing "'traffic' in"
        # Actual: ValueError: 'traffic' in <temporary file> must be a list.
        with self.assertRaisesRegex(ValueError, "'traffic' in"):
            load_text('{"traffic": 1}')

    def test_passes_all_last_wrong(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Passes through the loop: n = 4, the last one is wrong
        # Expected: ValueError containing "'incidents' in"
        # Actual: ValueError: 'incidents' in <temporary file> must be a list.
        with self.assertRaisesRegex(ValueError, "'incidents' in"):
            load_text('{"incidents": 1}')

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Passes through the loop: n = 4
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_text("{}")
        self.assertEqual(result, empty_data())

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Passes through the loop: 0, the function returns before the loop
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("no_such_file.json")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
