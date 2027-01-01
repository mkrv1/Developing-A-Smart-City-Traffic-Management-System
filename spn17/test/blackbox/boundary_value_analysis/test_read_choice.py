"""Black-box testing, boundary value analysis.

Function: traffic_app.menu.read_choice
Tool: unittest, coverage.py

Range: option number, valid range 1 to 5 (a = 1, b = 5).
"""

import unittest

from traffic_app.menu import read_choice


class ReadChoiceBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: random low value less than a: -30
        # Expected: ValueError containing "-30 is not an option"
        # Actual: ValueError: -30 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "-30 is not an option"):
            read_choice("-30")

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: just below a: 0
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            read_choice("0")

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: a itself: 1
        # Expected: 1
        # Actual: 1
        result = read_choice("1")
        self.assertEqual(result, 1)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: just above a: 2
        # Expected: 2
        # Actual: 2
        result = read_choice("2")
        self.assertEqual(result, 2)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: between a and b: 3
        # Expected: 3
        # Actual: 3
        result = read_choice("3")
        self.assertEqual(result, 3)

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: just below b: 4
        # Expected: 4
        # Actual: 4
        result = read_choice("4")
        self.assertEqual(result, 4)

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: b itself: 5
        # Expected: 5
        # Actual: 5
        result = read_choice("5")
        self.assertEqual(result, 5)

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: just above b: 6
        # Expected: ValueError containing "6 is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "6 is not an option"):
            read_choice("6")

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Boundary value: random high value above b: 77
        # Expected: ValueError containing "77 is not an option"
        # Actual: ValueError: 77 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "77 is not an option"):
            read_choice("77")


if __name__ == "__main__":
    unittest.main()
