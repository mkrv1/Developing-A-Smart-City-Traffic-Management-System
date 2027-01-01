"""White-box testing, branch testing.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] the incident does not exist
    [2] the incident is already resolved

Branches to cover: 1T, 1F, 2T, 2F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentBranchTest(unittest.TestCase):

    def test_resolved_before(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # New branches: 1F, 2T
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N1 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            resolve_incident(data, "N1")
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1", active=False)])
        )

    def test_missing(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N8 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N8")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_resolved_now(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # New branches: 2F
        data = sample(incidents=[incident("N1")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])


if __name__ == "__main__":
    unittest.main()
