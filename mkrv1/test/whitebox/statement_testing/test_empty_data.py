"""White-box testing, statement testing.

Function: traffic_app.storage.empty_data
Tool: unittest, coverage.py

The function has 1 statements. Together the tests below execute all of them: 1
/ 1 = 100% statement coverage.
"""

import unittest

from traffic_app.storage import empty_data


class EmptyDataStatementTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Statements: 1 new, 1 of 1 covered so far (100%)
        # Expected: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = empty_data()
        self.assertEqual(
            result,
            {"intersections": [], "roads": [], "traffic": [], "incidents": []},
        )


if __name__ == "__main__":
    unittest.main()
