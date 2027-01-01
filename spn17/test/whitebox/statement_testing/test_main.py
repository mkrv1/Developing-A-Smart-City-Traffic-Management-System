"""White-box testing, statement testing.

Function: main.main
Tool: unittest, coverage.py

The function has 3 statements. Together the tests below execute all of them: 3
/ 3 = 100% statement coverage.
"""

import unittest

from testing_helpers import main_session


class MainStatementTest(unittest.TestCase):

    def test_cannot_start(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: main.main
        # Statements: 3 new, 3 of 3 covered so far (100%)
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = main_session([], "5")
        self.assertIn("Could not start: ", result["output"])


if __name__ == "__main__":
    unittest.main()
