"""White-box testing, branch testing.

Function: traffic_app.menu.read_choice
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the text is empty after trimming
    [2] the text is not a whole number
    [3] the number is not in OPTIONS

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F.
"""

import unittest

from traffic_app.menu import read_choice


class ReadChoiceBranchTest(unittest.TestCase):

    def test_not_option(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # New branches: 1F, 2F, 3T
        # Expected: ValueError containing "42 is not an option"
        # Actual: ValueError: 42 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "42 is not an option"):
            read_choice("42")

    def test_empty(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # New branches: 1T
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("\t")

    def test_not_number(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # New branches: 2T
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'two' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("two")

    def test_valid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # New branches: 3F
        # Expected: 2
        # Actual: 2
        result = read_choice("2")
        self.assertEqual(result, 2)


if __name__ == "__main__":
    unittest.main()
