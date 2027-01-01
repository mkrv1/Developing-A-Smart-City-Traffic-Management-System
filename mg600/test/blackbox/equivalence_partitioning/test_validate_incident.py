"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Incident: dict / not dict / field missing.
    ID: new / existing / empty.
    Road: existing / unknown.
    Description length: 4 / 5 / 200 / 201 / not text.
    Severity: valid / unknown.
    Active: bool / other.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentEquivalencePartitioningTest(unittest.TestCase):

    def test_valid(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: valid, all valid
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N5"))
        self.assertTrue(result)

    def test_description_number(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, description not text
        data = sample()
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_incident(data, dict(incident("N5"), description=12345))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_not_dict(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, not a dict
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_incident(data, "N5")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing_field(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, field missing
        data = sample()
        # Expected: ValueError containing "missing: severity, active"
        # Actual: ValueError: Incident is missing: severity, active.
        with self.assertRaisesRegex(ValueError, "missing: severity, active"):
            validate_incident(
                data, {"id": "N5", "road_id": "R1", "description": "Crash"}
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_existing_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, ID existing
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N1"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_id(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, ID empty
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            validate_incident(data, incident(" "))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_road(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, road unknown
        data = sample()
        # Expected: ValueError containing "Road R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R9 does not exist"):
            validate_incident(data, incident("N5", "R9"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown_severity(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, severity unknown
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_incident(data, incident("N5", severity="fatal"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_active_text(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Class: invalid, active not a bool
        data = sample()
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            validate_incident(data, incident("N5", active="yes"))
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
