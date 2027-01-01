"""White-box testing, condition testing.

Function: traffic_app.storage.load_data
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] os.path.exists(path)
    a=T: test_value_not_list
    a=F: test_no_file

Condition 2:
    [a] isinstance(data, dict)
    a=T: test_value_not_list
    a=F: test_not_object

Condition 3:
    [a] isinstance(value, list)
    a=T: test_value_not_list
    a=F: test_value_not_list

Condition 4 (in _check_path):
    [a] isinstance(path, str)
    [b] path.strip()
    a=T b=T: test_value_not_list
    a=T b=F: test_bad_path
    a=F b=T: impossible, the path is not text, so strip() cannot be called
    a=F b=F: impossible, the path is not text, so strip() cannot be called
"""

import unittest

from testing_helpers import load_text
from traffic_app.storage import empty_data, load_data


class LoadDataConditionTest(unittest.TestCase):

    def test_value_not_list(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Conditions: 1: a=T; 2: a=T; 3: a=F; 3: a=T; 4: a=T b=T
        # Expected: ValueError containing "'traffic' in .* must be a list"
        # Actual: ValueError: 'traffic' in <temporary file> must be a list.
        with self.assertRaisesRegex(
            ValueError, "'traffic' in .* must be a list"
        ):
            load_text('{"traffic": 5}')

    def test_bad_path(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Conditions: 4: a=T b=F
        # Expected: ValueError containing "file path is required"
        # Actual: ValueError: A file path is required.
        with self.assertRaisesRegex(ValueError, "file path is required"):
            load_data(" ")

    def test_no_file(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Conditions: 1: a=F
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = load_data("missing_file.json")
        self.assertEqual(result, empty_data())

    def test_not_object(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.load_data
        # Conditions: 2: a=F
        # Expected: ValueError containing "must contain a JSON object"
        # Actual: ValueError: <temporary file> must contain a JSON object.
        with self.assertRaisesRegex(ValueError, "must contain a JSON object"):
            load_text('"text"')


if __name__ == "__main__":
    unittest.main()
