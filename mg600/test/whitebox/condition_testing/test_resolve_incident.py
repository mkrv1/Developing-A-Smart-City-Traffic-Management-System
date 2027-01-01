"""White-box testing, condition testing.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] incident["active"]
    a=T: test_resolved_now
    a=F: test_already_resolved

Condition 2 (in _find_incident):
    [a] incident["id"] == incident_id
    a=T: test_already_resolved
    a=F: test_already_resolved
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentConditionTest(unittest.TestCase):

    def test_already_resolved(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Conditions: 1: a=F; 2: a=F; 2: a=T
        data = sample()
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N3 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            resolve_incident(data, "N3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_resolved_now(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Conditions: 1: a=T
        data = sample(incidents=[incident("N1")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])


if __name__ == "__main__":
    unittest.main()
