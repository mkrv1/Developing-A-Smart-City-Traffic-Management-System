"""White-box testing, statement testing.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

The function and its helpers (_find_incident) have 9 statements. Together the
tests below execute all of them: 9 / 9 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentStatementTest(unittest.TestCase):

    def test_resolved_now(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Statements: 7 new, 7 of 9 covered so far (77%)
        data = sample(incidents=[incident("N1")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])

    def test_missing(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Statements: 1 new, 8 of 9 covered so far (88%)
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_resolved_before(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Statements: 1 new, 9 of 9 covered so far (100%)
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N1 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            resolve_incident(data, "N1")
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", active=False)])
        )


if __name__ == "__main__":
    unittest.main()
