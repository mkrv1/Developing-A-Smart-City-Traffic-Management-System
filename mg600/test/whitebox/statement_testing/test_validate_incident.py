"""White-box testing, statement testing.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

The function has 20 statements. Together the tests below execute all of them:
20 / 20 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentStatementTest(unittest.TestCase):

    def test_bad_active(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 11 new, 11 of 20 covered so far (55%)
        data = sample()
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            validate_incident(data, incident("N6", active=1))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 12 of 20 covered so far (60%)
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_incident(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 13 of 20 covered so far (65%)
        data = sample()
        # Expected: ValueError containing "missing: id, road_id, description,
        #   severity, active"
        # Actual: ValueError: Incident is missing: id, road_id, description,
        #   severity, active.
        with self.assertRaisesRegex(
            ValueError, "missing: id, road_id, description, severity, active"
        ):
            validate_incident(data, {})
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_id(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 14 of 20 covered so far (70%)
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            validate_incident(data, incident(5))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_duplicate(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 15 of 20 covered so far (75%)
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 16 of 20 covered so far (80%)
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            validate_incident(data, incident("N6", "R8"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_description_type(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 17 of 20 covered so far (85%)
        data = sample()
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_incident(data, dict(incident("N6"), description=None))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_description_length(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 18 of 20 covered so far (90%)
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N6"), description=""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_severity(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 19 of 20 covered so far (95%)
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_incident(data, incident("N6", severity="HIGH"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_valid(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Statements: 1 new, 20 of 20 covered so far (100%)
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N6", active=False))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
