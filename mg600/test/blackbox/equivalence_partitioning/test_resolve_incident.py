"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Incident: existing / unknown.
    State: active / already resolved.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentEquivalencePartitioningTest(unittest.TestCase):

    def test_active(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Class: valid, existing, active
        data = sample()
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])
        self.assertFalse(data["incidents"][0]["active"])

    def test_already_resolved(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Class: invalid, existing, resolved
        data = sample()
        # Expected: ValueError containing "already resolved"
        # Actual: ValueError: Incident N3 is already resolved.
        with self.assertRaisesRegex(ValueError, "already resolved"):
            resolve_incident(data, "N3")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_unknown(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Class: invalid, unknown ID
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_incidents(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Class: invalid, no incidents stored
        data = sample(incidents=[])
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N1")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[]))


if __name__ == "__main__":
    unittest.main()
