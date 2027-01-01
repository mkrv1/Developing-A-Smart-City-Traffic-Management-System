"""White-box testing, loop testing.

Function: traffic_app.storage.empty_data
Tool: unittest, coverage.py

Loop under test: the pass over LIST_KEYS, always n = 4 (0, 1, n - 1 and n + 1
passes cannot happen).
"""

import unittest

from traffic_app.storage import empty_data


class EmptyDataLoopTest(unittest.TestCase):

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.storage.empty_data
        # Passes through the loop: n = 4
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
