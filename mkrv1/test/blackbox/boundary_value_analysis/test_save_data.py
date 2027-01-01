"""Black-box testing, boundary value analysis.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

Range: length of the path, valid range 1 or more (a = 1), and number of saved
records (a = 0).
"""

import unittest

from testing_helpers import road, sample, save_and_read
from traffic_app.storage import empty_data


class SaveDataBoundaryValueAnalysisTest(unittest.TestCase):

    def test_path_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: path just below a: 0 characters
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            save_and_read(empty_data(), "")

    def test_path_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: path at a: 1 character
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "x")
        self.assertEqual(result, empty_data())

    def test_path_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: path just above a: 2 characters
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "xy")
        self.assertEqual(result, empty_data())

    def test_records_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: 0 saved records
        # Expected: len(result["roads"]) is 0
        # Actual: len(result["roads"]) is 0
        result = save_and_read(empty_data())
        self.assertEqual(len(result["roads"]), 0)

    def test_records_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: 1 saved record
        # Expected: len(result["roads"]) is 1
        # Actual: len(result["roads"]) is 1
        result = save_and_read(sample(roads=[road("R1")]))
        self.assertEqual(len(result["roads"]), 1)

    def test_one_folder(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: 1 new folder in the path
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "a/x.json")
        self.assertEqual(result, empty_data())

    def test_two_folders(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Boundary value: 2 new folders in the path
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "a/b/x.json")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
