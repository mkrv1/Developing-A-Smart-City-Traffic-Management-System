"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

Range: length of the description, valid range 5 to 200 characters (a = 5, b =
200).
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentBoundaryValueAnalysisTest(unittest.TestCase):

    def test_low_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: random low value less than a: 1 character
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N5"), description="x"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: just below a: 4 characters
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N5"), description="x" * 4))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: a itself: 5 characters
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="x" * 5)
        )
        self.assertTrue(result)

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: just above a: 6 characters
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="x" * 6)
        )
        self.assertTrue(result)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: random value between a and b: 87 characters
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="x" * 87)
        )
        self.assertTrue(result)

    def test_just_below_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: just below b: 199 characters
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="x" * 199)
        )
        self.assertTrue(result)

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: b itself: 200 characters
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, dict(incident("N5"), description="x" * 200)
        )
        self.assertTrue(result)

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: just above b: 201 characters
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(
                data, dict(incident("N5"), description="x" * 201)
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_high_value(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Boundary value: random high value above b: 950 characters
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(
                data, dict(incident("N5"), description="x" * 950)
            )
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
