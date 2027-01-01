"""White-box testing, statement testing.

Function: traffic_app.storage.save_data
Tool: unittest, coverage.py

The function has 11 statements. Together the tests below execute all of them:
11 / 11 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample, save_and_read
from traffic_app.storage import empty_data


class SaveDataStatementTest(unittest.TestCase):

    def test_with_folder(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Statements: 9 new, 9 of 11 covered so far (81%)
        # Expected: empty_data()
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = save_and_read(empty_data(), "new/data.json")
        self.assertEqual(result, empty_data())

    def test_not_dict(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Statements: 1 new, 10 of 11 covered so far (90%)
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Data must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            save_and_read(None)

    def test_no_list(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.save_data
        # Statements: 1 new, 11 of 11 covered so far (100%)
        # Expected: ValueError containing "missing the 'incidents' list"
        # Actual: ValueError: Data is missing the 'incidents' list.
        with self.assertRaisesRegex(
            ValueError, "missing the 'incidents' list"
        ):
            save_and_read(sample(incidents="none"))


if __name__ == "__main__":
    unittest.main()
