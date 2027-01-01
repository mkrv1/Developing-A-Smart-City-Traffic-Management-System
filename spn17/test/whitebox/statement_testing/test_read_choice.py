"""White-box testing, statement testing.

Function: traffic_app.menu.read_choice
Tool: unittest, coverage.py

The function has 9 statements. Together the tests below execute all of them: 9
/ 9 = 100% statement coverage.
"""

import unittest

from traffic_app.menu import read_choice


class ReadChoiceStatementTest(unittest.TestCase):

    def test_not_option(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Statements: 6 new, 6 of 9 covered so far (66%)
        # Expected: ValueError containing "42 is not an option"
        # Actual: ValueError: 42 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "42 is not an option"):
            read_choice("42")

    def test_empty(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Statements: 1 new, 7 of 9 covered so far (77%)
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("\t")

    def test_not_number(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Statements: 1 new, 8 of 9 covered so far (88%)
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'two' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("two")

    def test_valid(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Statements: 1 new, 9 of 9 covered so far (100%)
        # Expected: 2
        # Actual: 2
        result = read_choice("2")
        self.assertEqual(result, 2)


if __name__ == "__main__":
    unittest.main()
