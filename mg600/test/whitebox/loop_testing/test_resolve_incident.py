"""White-box testing, loop testing.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

Loop under test: inside _find_incident: for incident in incidents, n = 3; it
stops at the match.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentLoopTest(unittest.TestCase):

    def test_passes_zero(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Passes through the loop: 0
        data = sample(incidents=[])
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N1")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[]))

    def test_passes_one(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Passes through the loop: 1
        data = sample(
            incidents=[incident("N1"), incident("N2"), incident("N3")]
        )
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])

    def test_passes_two(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Passes through the loop: n - 1 = 2
        data = sample(
            incidents=[incident("N1"), incident("N2"), incident("N3")]
        )
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N2")
        self.assertFalse(result["active"])

    def test_passes_all(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Passes through the loop: n = 3
        data = sample(
            incidents=[incident("N1"), incident("N2"), incident("N3")]
        )
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N3")
        self.assertFalse(result["active"])

    def test_passes_all_no_match(self):
        # Technique: loop testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Passes through the loop: n = 3, not found
        data = sample(
            incidents=[incident("N1"), incident("N2"), incident("N3")]
        )
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N4 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N4")
        # Nothing was changed.
        self.assertEqual(
            data,
            sample(incidents=[incident("N1"), incident("N2"), incident("N3")]),
        )


if __name__ == "__main__":
    unittest.main()
