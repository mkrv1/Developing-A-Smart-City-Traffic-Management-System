"""Black-box testing, boundary value analysis.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

Range: length of the path, valid range 1 or more (a = 1), and number of records
in the file (a = 0).
"""

import unittest

from testing_helpers import load_text
from traffic_app.storage import empty_data, load_data


class LoadDataBoundaryValueAnalysisTest(unittest.TestCase):

    def test_path_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Boundary value: path just below a: 0 characters
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data("")

    def test_path_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Boundary value: path at a: 1 character
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("x")
        self.assertEqual(result, empty_data())

    def test_path_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Boundary value: path just above a: 2 characters
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("xy")
        self.assertEqual(result, empty_data())

    def test_records_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Boundary value: 0 records in the file
        # Expected: len(result["roads"]) is 0
        # Actual: len(result["roads"]) is 0
        result = load_text('{"roads": []}')
        self.assertEqual(len(result["roads"]), 0)

    def test_records_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Boundary value: 1 record in the file
        # Expected: len(result["roads"]) is 1
        # Actual: len(result["roads"]) is 1
        result = load_text('{"roads": [{"id": "R1"}]}')
        self.assertEqual(len(result["roads"]), 1)

    def test_file_at_zero_length(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Boundary value: file of 0 characters
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   value: line 1 column 1 (char 0)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("")


if __name__ == "__main__":
    unittest.main()
