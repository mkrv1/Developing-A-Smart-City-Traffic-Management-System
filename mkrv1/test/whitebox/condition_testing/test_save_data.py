"""White-box testing, condition testing.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] isinstance(data, dict)
    a=T: test_no_list
    a=F: test_not_dict

Condition 2:
    [a] isinstance(data.get(key), list)
    a=T: test_no_list
    a=F: test_no_list

Condition 3:
    [a] folder
    a=T: test_with_folder
    a=F: test_no_folder
"""

import unittest

from testing_helpers import sample, save_and_read
from traffic_app.storage import empty_data


class SaveDataConditionTest(unittest.TestCase):

    def test_no_list(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Conditions: 1: a=T; 2: a=F; 2: a=T
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            save_and_read(sample(incidents="none"))

    def test_not_dict(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Conditions: 1: a=F
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read(None)

    def test_with_folder(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Conditions: 3: a=T
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "new/data.json")
        self.assertEqual(result, empty_data())

    def test_no_folder(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Conditions: 3: a=F
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "data.json")
        self.assertEqual(result, empty_data())


if __name__ == "__main__":
    unittest.main()
