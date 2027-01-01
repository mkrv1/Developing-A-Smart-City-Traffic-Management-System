"""Black-box testing, category partition.

Function: traffic_app.incidents.validate_incident
Tool: TSLgenerator, unittest, coverage.py

The test specification is tsl/validate_incident. TSLgenerator turned it into
the 13 test frames in tsl/validate_incident.tsl. Each test below is one of
those frames with real values.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentCategoryPartitionTest(unittest.TestCase):

    def test_frame_1_not_a_dict(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 1 <error> Record = not a dict
        data = sample()
        # Expected: ValueError containing "must be a dictionary"
        # Actual: ValueError: Incident must be a dictionary.
        with self.assertRaisesRegex(ValueError, "must be a dictionary"):
            validate_incident(data, "N5")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_2_field_missing(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 2 <error> Record = field missing
        data = sample()
        # Expected: ValueError containing "missing: severity, active"
        # Actual: ValueError: Incident is missing: severity, active.
        with self.assertRaisesRegex(ValueError, "missing: severity, active"):
            validate_incident(
                data, {"id": "N5", "road_id": "R1", "description": "Crash"}
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_3_already_used(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 3 <error> Incident ID = already used
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N1"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_4_blank(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 4 <error> Incident ID = blank
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            validate_incident(data, incident(" "))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_5_unknown_road(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 5 <error> Road = unknown road
        data = sample()
        # Expected: ValueError containing "Road R9 does not exist"
        # Actual: ValueError: Road R9 does not exist.
        with self.assertRaisesRegex(ValueError, "Road R9 does not exist"):
            validate_incident(data, incident("N5", "R9"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_6_too_short(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 6 <error> Description = too short
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(data, dict(incident("N5"), description=" Fire "))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_7_too_long(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 7 <error> Description = too long
        data = sample()
        # Expected: ValueError containing "5 to 200"
        # Actual: ValueError: Description must be 5 to 200 characters.
        with self.assertRaisesRegex(ValueError, "5 to 200"):
            validate_incident(
                data, dict(incident("N5"), description="x" * 201)
            )
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_8_not_text(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 8 <error> Description = not text
        data = sample()
        # Expected: ValueError containing "must be text"
        # Actual: ValueError: Description must be text.
        with self.assertRaisesRegex(ValueError, "must be text"):
            validate_incident(data, dict(incident("N5"), description=12345))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_9_unknown_severity(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 9 <error> Severity = unknown severity
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            validate_incident(data, incident("N5", severity="fatal"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_10_another_value(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 10 <error> Active = another value
        data = sample()
        # Expected: ValueError containing "True or False"
        # Actual: ValueError: Active must be True or False.
        with self.assertRaisesRegex(ValueError, "True or False"):
            validate_incident(data, incident("N5", active="yes"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_frame_11_complete_new_existing_normal_low_true_or_false(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 11 Record = complete, Incident ID = new, Road = existing,
        #   Description = normal, Severity = low, Active = True or False
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N5"))
        self.assertTrue(result)

    def test_frame_12_complete_new_existing_normal_medium_true_or_false(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 12 Record = complete, Incident ID = new, Road = existing,
        #   Description = normal, Severity = medium, Active = True or False
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N5", severity="medium"))
        self.assertTrue(result)

    def test_frame_13_complete_new_existing_normal_high_true_or_false(self):
        # Technique: category partition
        # Tool: TSLgenerator, unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Test frame: 13 Record = complete, Incident ID = new, Road = existing,
        #   Description = normal, Severity = high, Active = True or False
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(
            data, incident("N5", severity="high", active=False)
        )
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
