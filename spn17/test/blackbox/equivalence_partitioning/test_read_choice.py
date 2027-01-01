"""Black-box testing, equivalence partitioning.

Function: traffic_app.menu.read_choice
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Text: empty / whole number / other.
    Number: 1 / 5 / 0 / 6 / negative.
    Format: exact / spaces around.
"""

import unittest

from traffic_app.menu import read_choice


class ReadChoiceEquivalencePartitioningTest(unittest.TestCase):

    def test_spaces(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Class: valid, spaces around
        # Expected: 3
        # Actual: 3
        result = read_choice(" 3 ")
        self.assertEqual(result, 3)

    def test_negative(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Class: invalid, number negative
        # Expected: ValueError containing "-1 is not an option"
        # Actual: ValueError: -1 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "-1 is not an option"):
            read_choice("-1")

    def test_decimal(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Class: invalid, not a whole number
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: '2.5' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("2.5")

    def test_word(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Class: invalid, word
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'abc' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("abc")

    def test_empty(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Class: invalid, empty
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("")

    def test_only_spaces(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Class: invalid, only spaces
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("   ")


if __name__ == "__main__":
    unittest.main()
