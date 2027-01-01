"""White-box testing, condition testing.

Function: traffic_app.traffic.validate_level
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] level is None
    a=T: test_none
    a=F: test_unknown

Condition 2:
    [a] isinstance(level, str)
    a=T: test_unknown
    a=F: test_not_text

Condition 3:
    [a] cleaned
    a=T: test_unknown
    a=F: test_empty

Condition 4:
    [a] cleaned not in LEVELS
    a=T: test_unknown
    a=F: test_valid
"""

import unittest

from traffic_app.traffic import validate_level


class ValidateLevelConditionTest(unittest.TestCase):

    def test_unknown(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Conditions: 1: a=F; 2: a=T; 3: a=T; 4: a=T
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("lowest")

    def test_none(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Conditions: 1: a=T
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            validate_level(None)

    def test_not_text(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Conditions: 2: a=F
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_level(["low"])

    def test_empty(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Conditions: 3: a=F
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level(" ")

    def test_valid(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Conditions: 4: a=F
        # Expected: "low"
        # Actual: "low"
        result = validate_level("Low")
        self.assertEqual(result, "low")


if __name__ == "__main__":
    unittest.main()
