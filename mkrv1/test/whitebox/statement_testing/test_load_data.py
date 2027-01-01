"""White-box testing, statement testing.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

The function and its helpers (_check_path) have 16 statements. Together the
tests below execute all of them: 16 / 16 = 100% statement coverage.
"""

import unittest

from testing_helpers import load_text
from traffic_app.storage import empty_data, load_data


class LoadDataStatementTest(unittest.TestCase):

    def test_bad_list(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Statements: 11 new, 11 of 16 covered so far (68%)
        # Expected: ValueError containing "'intersections' in .* must be a
        #   list"
        # Actual: ValueError: 'intersections' in <temporary file> must be a
        #   list.
        with self.assertRaisesRegex(
            ValueError, "'intersections' in .* must be a list"
        ):
            load_text('{"intersections": null}')

    def test_bad_path(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Statements: 1 new, 12 of 16 covered so far (75%)
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data(" ")

    def test_no_file(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Statements: 1 new, 13 of 16 covered so far (81%)
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("missing_file.json")
        self.assertEqual(result, empty_data())

    def test_bad_json(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Statements: 1 new, 14 of 16 covered so far (87%)
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   property name enclosed in double quotes: line 1 column 2 (char 1)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("{")

    def test_not_object(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Statements: 1 new, 15 of 16 covered so far (93%)
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            load_text('"text"')

    def test_loaded(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Statements: 1 new, 16 of 16 covered so far (100%)
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_text("{}")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
