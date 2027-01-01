"""Black-box testing, boundary value analysis.

Function: traffic_app.traffic.validate_level
Tool: unittest, coverage.py

Range: length of the trimmed level, valid range 3 (low) to 6 (medium)
characters (a = 3, b = 6).
"""

import unittest

from traffic_app.traffic import validate_level


class ValidateLevelBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: random low value less than a: 0 characters
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level("")

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: just below a: 2 characters
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("lo")

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: a itself: 3 characters
        # Expected: "low"
        # Actual: "low"
        result = validate_level("low")
        self.assertEqual(result, "low")

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: just above a: 4 characters
        # Expected: "high"
        # Actual: "high"
        result = validate_level("high")
        self.assertEqual(result, "high")

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: just below b: 5 characters
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("mediu")

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: b itself: 6 characters
        # Expected: "medium"
        # Actual: "medium"
        result = validate_level("medium")
        self.assertEqual(result, "medium")

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: just above b: 7 characters
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("mediums")

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Boundary value: random high value above b: 40 characters
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("high" * 10)


if __name__ == "__main__":
    unittest.main()
