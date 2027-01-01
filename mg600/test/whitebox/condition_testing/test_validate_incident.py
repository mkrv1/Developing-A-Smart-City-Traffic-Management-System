"""White-box testing, condition testing.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] isinstance(incident, dict)
    a=T: test_bad_active
    a=F: test_not_dict

Condition 2:
    [a] field not in incident
    a=T: test_missing
    a=F: test_bad_active

Condition 3:
    [a] missing
    a=T: test_missing
    a=F: test_bad_active

Condition 4:
    [a] isinstance(incident["id"], str)
    [b] incident["id"].strip()
    a=T b=T: test_bad_active
    a=T b=F: test_empty_id
    a=F b=T: impossible, the ID is not text, so strip() cannot be called
    a=F b=F: impossible, the ID is not text, so strip() cannot be called

Condition 5:
    [a] any((other["id"] == incident["id"] for other in data.get("incidents",
        [])))
    a=T: test_duplicate
    a=F: test_bad_active

Condition 6:
    [a] find_road(data, incident["road_id"]) is None
    a=T: test_no_road
    a=F: test_bad_active

Condition 7:
    [a] isinstance(incident["description"], str)
    a=T: test_bad_active
    a=F: test_description_type

Condition 8:
    [a] MIN_DESCRIPTION <= len(incident["description"].strip())
    [b] len(incident["description"].strip()) <= MAX_DESCRIPTION
    a=T b=T: test_bad_active
    a=T b=F: test_description_long
    a=F b=T: test_description_length
    a=F b=F: impossible, a length cannot be under 5 and also over 200

Condition 9:
    [a] incident["severity"] not in SEVERITIES
    a=T: test_bad_severity
    a=F: test_bad_active

Condition 10:
    [a] isinstance(incident["active"], bool)
    a=T: test_valid
    a=F: test_bad_active
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentConditionTest(unittest.TestCase):

    def test_bad_active(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 1: a=T; 2: a=F; 3: a=F; 4: a=T b=T; 5: a=F; 6: a=F; 7:
        #   a=T; 8: a=T b=T; 9: a=F; 10: a=F
        data = sample()
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            validate_incident(data, incident("N6", active=1))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_missing(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 2: a=T; 3: a=T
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

    def test_not_dict(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 1: a=F
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_incident(data, [])
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_duplicate(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 5: a=T
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_road(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 6: a=T
        data = sample()
        # Expected: ValueError containing "Road R8 does not exist"
        # Actual: ValueError: Road R8 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R8 does not exist"):
            validate_incident(data, incident("N6", "R8"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_description_type(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 7: a=F
        data = sample()
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_incident(data, dict(incident("N6"), description=None))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_description_length(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 8: a=F b=T
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N6"), description=""))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_bad_severity(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 9: a=T
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_incident(data, incident("N6", severity="HIGH"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_valid(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 10: a=T
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N6", active=False))
        self.assertTrue(result)

    def test_description_long(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 8: a=T b=F
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(
                data, dict(incident("N5"), description="x" * 201)
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_empty_id(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Conditions: 4: a=T b=F
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            validate_incident(data, incident(" "))
        # Nothing was changed.
        self.assertEqual(data, sample())


if __name__ == "__main__":
    unittest.main()
