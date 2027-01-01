"""White-box testing, statement testing.

Function: traffic_app.incidents.report_incident
Tool: unittest, coverage.py

The function has 4 statements. Together the tests below execute all of them: 4
/ 4 = 100% statement coverage.
"""

import unittest

from testing_helpers import sample
from traffic_app.incidents import report_incident


class ReportIncidentStatementTest(unittest.TestCase):

    def test_reported(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.report_incident
        # Statements: 4 new, 4 of 4 covered so far (100%)
        data = sample()
        # Expected: result["id"] is "N7"
        # Actual: result["id"] is "N7"
        result = report_incident(data, "N7", "R1", "Fallen tree", "low")
        self.assertEqual(result["id"], "N7")
        self.assertEqual(data["incidents"][-1], result)


if __name__ == "__main__":
    unittest.main()
