"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

Range: active incidents out of 2 (a = 0, b = 2).
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


class IncidentSummaryBoundaryValueAnalysisTest(unittest.TestCase):

    def test_no_incidents(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Boundary value: no incidents at all
        data = sample(incidents=[])
        # Expected: result["total"] is 0
        # Actual: result["total"] is 0
        result = incident_summary(data)
        self.assertEqual(result["total"], 0)

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Boundary value: a itself: 0 of 2 active
        data = sample(
            incidents=[
                incident("N1", active=False),
                incident("N2", active=False),
            ]
        )
        # Expected: result["active"] is 0
        # Actual: result["active"] is 0
        result = incident_summary(data)
        self.assertEqual(result["active"], 0)
        self.assertEqual(result["resolved"], 2)

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Boundary value: between a and b: 1 of 2 active
        data = sample(incidents=[incident("N1"), incident("N2", active=False)])
        # Expected: result["active"] is 1
        # Actual: result["active"] is 1
        result = incident_summary(data)
        self.assertEqual(result["active"], 1)
        self.assertEqual(result["resolved"], 1)

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Boundary value: b itself: 2 of 2 active
        data = sample(incidents=[incident("N1"), incident("N2")])
        # Expected: result["active"] is 2
        # Actual: result["active"] is 2
        result = incident_summary(data)
        self.assertEqual(result["active"], 2)
        self.assertEqual(result["resolved"], 0)


if __name__ == "__main__":
    unittest.main()
