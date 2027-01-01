"""White-box testing, branch testing.

Function: traffic_app.storage.empty_data
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    none

Branches to cover: none, the code is a straight line.
"""

import unittest

from traffic_app.storage import empty_data


class EmptyDataBranchTest(unittest.TestCase):

    def test_only_path(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # New branches: none (straight-line code)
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
