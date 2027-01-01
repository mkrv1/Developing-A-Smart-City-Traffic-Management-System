"""White-box testing, branch testing.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] path is not non-empty text
    [2] data is not a dict
    [3] one of the four lists is missing
    [4] the path has a folder

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import sample, save_and_read
from traffic_app.storage import empty_data, save_data


class SaveDataBranchTest(unittest.TestCase):

    def test_with_folder(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # New branches: 1F, 2F, 3F, 4T
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "new/data.json")
        self.assertEqual(result, empty_data())

    def test_bad_path(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # New branches: 1T
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            save_data("  ", sample())

    def test_not_dict(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # New branches: 2T
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read(None)

    def test_no_list(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # New branches: 3T
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            save_and_read(sample(incidents="none"))

    def test_no_folder(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # New branches: 4F
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "data.json")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
