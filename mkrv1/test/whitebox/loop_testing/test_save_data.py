"""White-box testing, loop testing.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

Loop under test: for key in LIST_KEYS, n = 4 lists; it stops at the first
missing list.
"""

import unittest

from testing_helpers import save_and_read
from traffic_app.storage import empty_data


class SaveDataLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Passes through the loop: 0, the function stops before the loop
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read(None)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Passes through the loop: 1
        # Expected: ValueError containing "missing the 'intersections' list"
        # Actual: ValueError: Data is missing the 'intersections' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'intersections' list"
        ):
            save_and_read({})

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Passes through the loop: 2
        # Expected: ValueError containing "missing the 'roads' list"
        # Actual: ValueError: Data is missing the 'roads' list.
        with self.assertRaisesRegex(ValueError, "missing the 'roads' list"):
            save_and_read({"intersections": []})

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Passes through the loop: n - 1 = 3
        # Expected: ValueError containing "missing the 'traffic' list"
        # Actual: ValueError: Data is missing the 'traffic' list.
        with self.assertRaisesRegex(ValueError, "missing the 'traffic' list"):
            save_and_read({"intersections": [], "roads": []})

    def test_passes_all_last_missing(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Passes through the loop: n = 4, the last list is missing
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            save_and_read({"intersections": [], "roads": [], "traffic": []})

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Passes through the loop: n = 4
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data())
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
