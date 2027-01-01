"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.filter_incidents
Tool: unittest, coverage.py

Range: matching incidents out of 2 (a = 0, b = 2).
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import filter_incidents


class FilterIncidentsBoundaryValueAnalysisTest(unittest.TestCase):

    def test_no_incidents(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Boundary value: no incidents at all
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R1", "low")
        self.assertEqual(result, [])

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Boundary value: a itself: 0 of 2 match
        data = sample(
            incidents=[incident("N1", "R2"), incident("N2", "R1", "high")]
        )
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R1", "low")
        self.assertEqual(result, [])

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Boundary value: between a and b: 1 of 2 matches
        data = sample(incidents=[incident("N1", "R2"), incident("N2", "R1")])
        # Expected: IDs ["N2"]
        # Actual: IDs ["N2"]
        result = filter_incidents(data, "R1", "low")
        self.assertEqual([item["id"] for item in result], ["N2"])

    def test_at_b(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # Boundary value: b itself: 2 of 2 match
        data = sample(incidents=[incident("N1", "R1"), incident("N2", "R1")])
        # Expected: IDs ["N1", "N2"]
        # Actual: IDs ["N1", "N2"]
        result = filter_incidents(data, "R1", "low")
        self.assertEqual([item["id"] for item in result], ["N1", "N2"])


if __name__ == "__main__":
    unittest.main()
