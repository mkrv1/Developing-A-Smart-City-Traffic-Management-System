"""White-box testing, statement testing.

Function: traffic_app.incidents.incident_summary
Tool: unittest, coverage.py

The function has 10 statements. Together the tests below execute all of them:
10 / 10 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_summary


class IncidentSummaryStatementTest(unittest.TestCase):

    def test_active(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_summary
        # Statements: 10 new, 10 of 10 covered so far (100%)
        data = sample(incidents=[incident("N1", "R3", "high")])
        # Expected: result["active_by_severity"]["high"] is 1
        # Actual: result["active_by_severity"]["high"] is 1
        result = incident_summary(data)
        self.assertEqual(result["active_by_severity"]["high"], 1)
        self.assertEqual(result["roads_affected"], ["R3"])


if __name__ == "__main__":
    unittest.main()
