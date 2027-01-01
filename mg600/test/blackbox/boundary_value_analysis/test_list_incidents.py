"""Black-box testing, boundary value analysis.

Function: traffic_app.incidents.list_incidents
Tool: unittest, coverage.py

Range: number of stored incidents, valid range 0 or more (a = 0, no upper
limit).
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import list_incidents


class ListIncidentsBoundaryValueAnalysisTest(unittest.TestCase):

    def test_at_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Boundary value: a itself: 0 incidents
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = list_incidents(data)
        self.assertEqual(result, [])

    def test_just_above_a(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Boundary value: just above a: 1 incident
        data = sample(incidents=[incident("N1")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = list_incidents(data)
        self.assertEqual([item["id"] for item in result], ["N1"])

    def test_middle(self):
        # Technique: boundary value analysis
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.list_incidents
        # Boundary value: a value inside the range: 4 incidents
        data = sample(
            incidents=[
                incident("N4"),
                incident("N2"),
                incident("N3"),
                incident("N1"),
            ]
        )
        # Expected: IDs ["N1", "N2", "N3", "N4"]
        # Actual: IDs ["N1", "N2", "N3", "N4"]
        result = list_incidents(data)
        self.assertEqual(
            [item["id"] for item in result], ["N1", "N2", "N3", "N4"]
        )


if __name__ == "__main__":
    unittest.main()
