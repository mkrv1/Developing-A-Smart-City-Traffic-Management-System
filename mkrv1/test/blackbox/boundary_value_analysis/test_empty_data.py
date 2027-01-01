"""Black-box testing, boundary value analysis.

Function: traffic_app.storage.empty_data
Tool: unittest, coverage.py

Range: output only: length of every list, always 0 (a = b = 0).
"""

import unittest

from traffic_app.storage import empty_data


class EmptyDataBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Boundary value: a itself: every list has 0 records
        # Expected: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        # Actual: {"intersections": [], "roads": [], "traffic": [],
        #   "incidents": []}
        result = empty_data()
        self.assertEqual(
            result,
            {"intersections": [], "roads": [], "traffic": [], "incidents": []},
        )

    def test_number_of_lists(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Boundary value: the output has exactly 4 lists
        # Expected: len(result) is 4
        # Actual: len(result) is 4
        result = empty_data()
        self.assertEqual(len(result), 4)


if __name__ == "__main__":
    unittest.main()
