"""White-box testing, loop testing.

Function: traffic_app.incidents.validate_incident
Tool: unittest, coverage.py

Loop under test: the search for the ID in the n = 4 incidents.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import validate_incident


class ValidateIncidentLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N1"))
        self.assertTrue(result)

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Passes through the loop: 1
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N1 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N1"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Passes through the loop: 2
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N2 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N2"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all_but_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Passes through the loop: n - 1 = 3
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N3 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N3"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Passes through the loop: n = 4
        data = sample()
        # Expected: ValueError containing "already exists"
        # Actual: ValueError: Incident N4 already exists.
        with self.assertRaisesRegex(ValueError, "already exists"):
            validate_incident(data, incident("N4"))
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.validate_incident
        # Passes through the loop: n = 4, not found
        data = sample()
        # Expected: True
        # Actual: True
        result = validate_incident(data, incident("N5"))
        self.assertTrue(result)


if __name__ == "__main__":
    unittest.main()
