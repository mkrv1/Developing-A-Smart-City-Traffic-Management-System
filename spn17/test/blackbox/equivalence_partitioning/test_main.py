"""Black-box testing, equivalence partitioning.

Function: main.main
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Working file: missing / damaged.
"""

import unittest

from testing_helpers import main_session


class MainEquivalencePartitioningTest(unittest.TestCase):

    def test_normal_run(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: main.main
        # Class: valid, file missing
        # Expected: "Goodbye." in result["output"] is True
        # Actual: "Goodbye." in result["output"] is True
        result = main_session(["5"])
        self.assertIn("Goodbye.", result["output"])

    def test_damaged_file(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: main.main
        # Class: valid, file damaged: message, no crash, file untouched
        # Expected: "Could not start: " in result["output"] is True
        # Actual: "Could not start: " in result["output"] is True
        result = main_session([], "{broken")
        self.assertIn("Could not start: ", result["output"])
        self.assertEqual(result["saved"], "{broken")


if __name__ == "__main__":
    unittest.main()
