"""White-box testing, branch testing.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] incident is not a dict
    [2] a field is missing
    [3] the ID is not non-empty text
    [4] another incident has this ID
    [5] the road does not exist
    [6] the description is not text
    [7] the trimmed description is not 5 to 200 characters
    [8] the severity is not in SEVERITIES
    [9] active is not True or False

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F, 5T, 5F, 6T, 6F, 7T, 7F, 8T,
8F, 9T, 9F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentBranchTest(unittest.TestCase):

    def test_bad_active(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 1F, 2F, 3F, 4F, 5F, 6F, 7F, 8F, 9T
        data = sample()
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            validate_incident(data, incident("N6", active=1))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_incident(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 2T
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
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 3T
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            validate_incident(data, incident(5))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_duplicate(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 4T
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 5T
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            validate_incident(data, incident("N6", "R8"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_description_type(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 6T
        data = sample()
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_incident(data, dict(incident("N6"), description=None))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_description_length(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 7T
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N6"), description=""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_severity(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 8T
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_incident(data, incident("N6", severity="HIGH"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_valid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # New branches: 9F
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N6", active=False))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
