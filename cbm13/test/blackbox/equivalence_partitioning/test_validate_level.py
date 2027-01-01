"""Black-box testing, equivalence partitioning.

Function: traffic_app.traffic.validate_level
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Type: None / not text / text.
    Text: empty / known level / unknown.
    Format: exact / upper case / spaces around.
"""

import unittest

from traffic_app.traffic import validate_level


class ValidateLevelEquivalencePartitioningTest(unittest.TestCase):

    def test_exact(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: valid, known, exact
        # Expected: "low"
        # Actual: "low"
        result = validate_level("low")
        self.assertEqual(result, "low")

    def test_upper_case(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: valid, known, upper case
        # Expected: "medium"
        # Actual: "medium"
        result = validate_level("MEDIUM")
        self.assertEqual(result, "medium")

    def test_spaces(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: valid, known, mixed case with spaces
        # Expected: "high"
        # Actual: "high"
        result = validate_level(" High ")
        self.assertEqual(result, "high")

    def test_none(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: invalid, None
        # Expected: ValueError containing "required"
        # Actual: ValueError: Traffic level is required.
        with self.assertRaisesRegex(ValueError, "required"):
            validate_level(None)

    def test_number(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: invalid, not text
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Traffic level must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_level(3)

    def test_empty(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: invalid, empty
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level("")

    def test_only_spaces(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: invalid, empty after trimming
        # Expected: ValueError containing "cannot be empty"
        # Actual: ValueError: Traffic level cannot be empty.
        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            validate_level("   ")

    def test_unknown(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.validate_level
        # Class: invalid, unknown word
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Traffic level must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_level("severe")


if __name__ == "__main__":
    unittest.main()
