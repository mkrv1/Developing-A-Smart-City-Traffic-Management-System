"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.resolve_incident
Tool: unittest, coverage.py

Range: incident number, valid range N1 to N2 in the test data (a = 1, b = 2).
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import resolve_incident


class ResolveIncidentBoundaryValueAnalysisTest(unittest.TestCase):

    def test_just_below_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Boundary value: just below a: N0
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N0 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N0")
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1"), incident("N2")])
        )

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Boundary value: a itself: N1
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N1")
        self.assertFalse(result["active"])

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Boundary value: b itself: N2
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: result["active"] is False
        # Actual: result["active"] is False
        result = resolve_incident(data, "N2")
        self.assertFalse(result["active"])

    def test_just_above_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Boundary value: just above b: N3
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N3 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N3")
        # Nothing was changed.
        self.assertEqual(
            data, sample(incidents=[incident("N1"), incident("N2")])
        )

    def test_no_incidents(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.resolve_incident
        # Boundary value: number of incidents at 0
        data = sample(incidents=[])
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N1 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            resolve_incident(data, "N1")
        # Nothing was changed.
        self.assertEqual(data, sample(incidents=[]))


if __name__ == "__main__":
    unittest.main()
