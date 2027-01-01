"""Black-box testing, category partition.

Function: traffic_app.menu.read_choice
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/read_choice. TSLgenerator turned it into the 7
test frames in tsl/read_choice.tsl. Each test below is one of those frames with
real values.
"""

import unittest

from traffic_app.menu import read_choice


class ReadChoiceCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_below_the_options(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 1 <error> Text = below the options
        # Expected: ValueError containing "0 is not an option"
        # Actual: ValueError: 0 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "0 is not an option"):
            read_choice("0")

    def test_frame_2_above_the_options(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 2 <error> Text = above the options
        # Expected: ValueError containing "6 is not an option"
        # Actual: ValueError: 6 is not an option. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "6 is not an option"):
            read_choice("6")

    def test_frame_3_decimal(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 3 <error> Text = decimal
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: '2.5' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("2.5")

    def test_frame_4_word(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 4 <error> Text = word
        # Expected: ValueError containing "not a whole number"
        # Actual: ValueError: 'abc' is not a whole number. Type 1 to 5.
        with self.assertRaisesRegex(ValueError, "not a whole number"):
            read_choice("abc")

    def test_frame_5_empty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 5 <error> Text = empty
        # Expected: ValueError containing "type a number"
        # Actual: ValueError: Please type a number from 1 to 5.
        with self.assertRaisesRegex(ValueError, "type a number"):
            read_choice("")

    def test_frame_6_an_option_exact(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 6 Text = an option, Spaces = exact
        # Expected: 1
        # Actual: 1
        result = read_choice("1")
        self.assertEqual(result, 1)

    def test_frame_7_an_option_spaces_around(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.menu.read_choice
        # Test frame: 7 Text = an option, Spaces = spaces around
        # Expected: 3
        # Actual: 3
        result = read_choice(" 3 ")
        self.assertEqual(result, 3)


if __name__ == "__main__":
    unittest.main()
