"""White-box testing, branch testing.

Function: traffic_app.traffic.validate_level
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] level is None
    [2] level is not text
    [3] level is empty after trimming
    [4] level is not in LEVELS

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from traffic_app.traffic import validate_level


class ValidateLevelBranchTest(unittest.TestCase):

    def test_unknown(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # New branches: 1F, 2F, 3F, 4T
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("lowest")

    def test_none(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # New branches: 1T
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            validate_level(None)

    def test_not_text(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # New branches: 2T
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_level(["low"])

    def test_empty(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # New branches: 3T
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level(" ")

    def test_valid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # New branches: 4F
        # Expected: "low"
        # Actual: "low"
        result = validate_level("Low")
        self.assertEqual(result, "low")


if __name__ == "__main__":
    unittest.main()
