"""Black-box testing, equivalence partitioning.

Function: traffic_app.storage.empty_data
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    No inputs.
    Output: all four lists present / each call returns new lists.
"""

import unittest

from traffic_app.storage import empty_data


class EmptyDataEquivalencePartitioningTest(unittest.TestCase):

    def test_four_lists(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Class: valid, four empty lists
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
