"""Black-box testing, category partition.

Function: traffic_app.traffic.validate_level
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/validate_level. TSLgenerator turned it into the
10 test frames in tsl/validate_level.tsl. Each test below is one of those
frames with real values.
"""

import unittest

from traffic_app.traffic import validate_level


class ValidateLevelCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_none(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 1 <error> Level = None
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            validate_level(None)

    def test_frame_2_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 2 <error> Level = not text
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_level(3)

    def test_frame_3_empty(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 3 <error> Level = empty
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level("")

    def test_frame_4_unknown_word(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 4 <error> Level = unknown word
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("severe")

    def test_frame_5_low_exact(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 5 Level = low, Format = exact
        # Expected: "low"
        # Actual: "low"
        result = validate_level("low")
        self.assertEqual(result, "low")

    def test_frame_6_low_upper_case_with_spaces(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 6 Level = low, Format = upper case with spaces
        # Expected: "low"
        # Actual: "low"
        result = validate_level(" LOW ")
        self.assertEqual(result, "low")

    def test_frame_7_medium_exact(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 7 Level = medium, Format = exact
        # Expected: "medium"
        # Actual: "medium"
        result = validate_level("medium")
        self.assertEqual(result, "medium")

    def test_frame_8_medium_upper_case_with_spaces(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 8 Level = medium, Format = upper case with spaces
        # Expected: "medium"
        # Actual: "medium"
        result = validate_level(" MEDIUM ")
        self.assertEqual(result, "medium")

    def test_frame_9_high_exact(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 9 Level = high, Format = exact
        # Expected: "high"
        # Actual: "high"
        result = validate_level("high")
        self.assertEqual(result, "high")

    def test_frame_10_high_upper_case_with_spaces(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Test frame: 10 Level = high, Format = upper case with spaces
        # Expected: "high"
        # Actual: "high"
        result = validate_level(" HIGH ")
        self.assertEqual(result, "high")


if __name__ == "__main__":
    unittest.main()
