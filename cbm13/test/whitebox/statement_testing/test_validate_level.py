"""White-box testing, statement testing.

Function: traffic_app.traffic.validate_level
Tool: unittest, coverage.py

The function has 10 statements. Together the tests below execute all of them:
10 / 10 = 100% statement coverage.
"""

import unittest

from traffic_app.traffic import validate_level


class ValidateLevelStatementTest(unittest.TestCase):

    def test_unknown(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Statements: 6 new, 6 of 10 covered so far (60%)
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("lowest")

    def test_none(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Statements: 1 new, 7 of 10 covered so far (70%)
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            validate_level(None)

    def test_not_text(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Statements: 1 new, 8 of 10 covered so far (80%)
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_level(["low"])

    def test_empty(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Statements: 1 new, 9 of 10 covered so far (90%)
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level(" ")

    def test_valid(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Statements: 1 new, 10 of 10 covered so far (100%)
        # Expected: "low"
        # Actual: "low"
        result = validate_level("Low")
        self.assertEqual(result, "low")


if __name__ == "__main__":
    unittest.main()
