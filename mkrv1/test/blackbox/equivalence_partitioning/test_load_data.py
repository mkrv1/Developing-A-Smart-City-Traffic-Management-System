"""Black-box testing, equivalence partitioning.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Path: valid / empty / not text / file missing.
    Content: complete / list missing / not JSON / not an object / a value that
        is not a list.
"""

import json
import unittest

from testing_helpers import load_text, sample
from traffic_app.storage import empty_data, load_data


class LoadDataEquivalencePartitioningTest(unittest.TestCase):

    def test_complete(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: valid, valid file, all lists
        # Expected: sample()
        # Actual: {"intersections": [{"id": "I1", "name": "Station"}, {"id":
        #   "I2", "name": "Market"}, {"id": "I3", "name": "Hospital"}, {"id":
        #   "I4", "name": "School"}, {"id": "I5", "name": "Stadium"}], "roads":
        #   [{"id": "R1", "name": "Station Roa...
        result = load_text(json.dumps(sample()))
        self.assertEqual(result, sample())

    def test_lists_missing(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: valid, valid file, lists missing
        # Expected: empty_data()
        # Actual: {"roads": [], "intersections": [], "traffic": [],
        #   "incidents": []}
        result = load_text('{"roads": []}')
        self.assertEqual(result, empty_data())

    def test_file_missing(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: valid, file does not exist
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("no_such_file.json")
        self.assertEqual(result, empty_data())

    def test_empty_path(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: invalid, path empty
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data("")

    def test_path_not_text(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: invalid, path not text
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data(None)

    def test_not_json(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: invalid, content not JSON
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   value: line 1 column 1 (char 0)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("hello")

    def test_empty_file(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: invalid, content empty
        # Expected: ValueError containing "not valid JSON"
        # Actual: ValueError: <temporary file> is not valid JSON: Expecting
        #   value: line 1 column 1 (char 0)
        with self.assertRaisesRegex(ValueError, "not valid JSON"):
            load_text("")

    def test_not_object(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: invalid, content not an object
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            load_text("[1, 2]")

    def test_value_not_list(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Class: invalid, a value is not a list
        # Expected: ValueError containing "'traffic' in .* must be a list"
        # Actual: ValueError: 'traffic' in <temporary file> must be a list.
        with self.assertRaisesRegex(
            ValueError, "'traffic' in .* must be a list"
        ):
            load_text('{"traffic": 5}')


if __name__ == "__main__":
    unittest.main()
