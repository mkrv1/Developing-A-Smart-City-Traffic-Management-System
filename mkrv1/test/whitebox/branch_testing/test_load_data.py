"""White-box testing, branch testing.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] path is not non-empty text
    [2] the file does not exist
    [3] the file is not valid JSON
    [4] the JSON is not an object
    [5] one of the four values is not a list

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F.
"""

import unittest

from testing_helpers import load_text
from traffic_app.storage import empty_data, load_data


class LoadDataBranchTest(unittest.TestCase):

    def test_bad_list(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # New branches: 1F, 2F, 3F, 4F, 5T
        # Expected: ValueError containing "'intersections' in .* must be a
        #   list"
        # Actual: ValueError: 'intersections' in <temporary file> must be a
        #   list.
        with self.assertRaisesRegex(
            ValueError, "'intersections' in .* must be a list"
        ):
            load_text('{"intersections": null}')

    def test_bad_path(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # New branches: 1T
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data(" ")

    def test_no_file(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # New branches: 2T
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("missing_file.json")
        self.assertEqual(result, empty_data())

    def test_bad_json(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # New branches: 3T
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   property name enclosed in double quotes: line 1 column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("{")

    def test_not_object(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # New branches: 4T
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            load_text('"text"')

    def test_loaded(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # New branches: 5F
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_text("{}")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
