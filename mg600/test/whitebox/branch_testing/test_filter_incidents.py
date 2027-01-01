"""White-box testing, branch testing.

Function: traffic_app.incidents.filter_incidents
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] severity is given and invalid
    [2] there is an incident
    [3] road_id is given and the incident is on another road
    [4] severity is given and the incident has another severity

Branches to cover: 1T, 1F, 2T, 2F, 3T, 3F, 4T, 4F.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import filter_incidents


class FilterIncidentsBranchTest(unittest.TestCase):

    def test_other_severity(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # New branches: 1F, 2T, 3F, 4T
        data = sample(incidents=[incident("N1", "R1", "low")])
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R1", "high")
        self.assertEqual(result, [])

    def test_bad_severity(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "low, medium or high"
        # Actual: ValueError: Severity must be low, medium or high.
        with self.assertRaisesRegex(ValueError, "low, medium or high"):
            filter_incidents(data, severity="")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_no_incidents(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # New branches: 2F
        data = sample(incidents=[])
        # Expected: []
        # Actual: []
        result = filter_incidents(data)
        self.assertEqual(result, [])

    def test_other_road(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # New branches: 3T
        data = sample(incidents=[incident("N1", "R1")])
        # Expected: []
        # Actual: []
        result = filter_incidents(data, "R2")
        self.assertEqual(result, [])

    def test_kept(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.filter_incidents
        # New branches: 4F
        data = sample(incidents=[incident("N1", "R1", "low")])
        # Expected: IDs ["N1"]
        # Actual: IDs ["N1"]
        result = filter_incidents(data, "R1", "low")
        self.assertEqual([item["id"] for item in result], ["N1"])


if __name__ == "__main__":
    unittest.main()
