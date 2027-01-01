"""White-box testing, branch testing.

Function: main.main
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] show_menu raises ValueError

Branches to cover: 1T, 1F.
"""

import unittest

from testing_helpers import main_session


class MainBranchTest(unittest.TestCase):

    def test_cannot_start(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # New branches: 1T
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = main_session([], "5")
        self.assertIn("Could not start: ", result["output"])

    def test_runs(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # New branches: 1F
        # Expected: "Goodbye." in result["output"] is True
        # Actual: "Goodbye." in result["output"] is True
        result = main_session(["5"], "{}")
        self.assertIn("Goodbye.", result["output"])


if __name__ == "__main__":
    unittest.main()
