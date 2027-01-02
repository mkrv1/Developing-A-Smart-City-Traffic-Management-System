"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

Range: priority score, output range 1 (low) to 5 (critical); critical starts at
4.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Boundary value: score 1, the lowest
        data = sample(traffic=[], incidents=[incident("N1")])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Boundary value: score 2
        data = sample(
            traffic=[], incidents=[incident("N1", severity="medium")]
        )
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_just_below_critical(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Boundary value: score 3, just below critical
        data = sample(traffic=[], incidents=[incident("N1", severity="high")])
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_at_critical(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Boundary value: score 4, where critical starts
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1", severity="high")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Boundary value: score 5, the highest
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1", severity="high"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")


if __name__ == "__main__":
    unittest.main()
