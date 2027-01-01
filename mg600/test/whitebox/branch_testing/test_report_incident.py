"""White-box testing, branch testing.

Function: traffic_app.incidents.report_incident
Tool: unittest, coverage.py

Each numbered condition has a true (T) and a false (F) branch:
    [1] validate_incident(incident) raises

Branches to cover: 1T, 1F.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import report_incident


class ReportIncidentBranchTest(unittest.TestCase):

    def test_invalid(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # New branches: 1T
        data = sample()
        # Expected: ValueError containing "non-empty text"
        # Actual: ValueError: Incident ID must be non-empty text.
        with self.assertRaisesRegex(ValueError, "non-empty text"):
            report_incident(data, "", "R1", "Fallen tree", "low")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_reported(self):
        # Technique: branch testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # New branches: 1F
        data = sample()
        # Expected: result["id"] is "N7"
        # Actual: result["id"] is "N7"
        result = report_incident(data, "N7", "R1", "Fallen tree", "low")
        self.assertEqual(result["id"], "N7")
        self.assertEqual(data["incidents"][-1], result)


if __name__ == "__main__":
    unittest.main()
