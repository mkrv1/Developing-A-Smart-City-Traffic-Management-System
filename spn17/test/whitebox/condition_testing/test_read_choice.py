"""White-box testing, condition testing.

Function: traffic_app.menu.read_choice
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] cleaned
    a=T: test_not_option
    a=F: test_empty

Condition 2:
    [a] choice not in OPTIONS
    a=T: test_not_option
    a=F: test_valid
"""

import unittest

from traffic_app.menu import read_choice


class ReadChoiceConditionTest(unittest.TestCase):

    def test_not_option(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Conditions: 1: a=T; 2: a=T
        # Expected: ValueError containing "42 is not an option"
        # Actual: ValueError: 42 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "42 is not an option"):
            read_choice("42")

    def test_empty(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Conditions: 1: a=F
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("\t")

    def test_valid(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Conditions: 2: a=F
        # Expected: 2
        # Actual: 2
        result = read_choice("2")
        self.assertEqual(result, 2)


if __name__ == "__main__":
    unittest.main()
