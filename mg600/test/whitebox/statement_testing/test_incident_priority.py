"""White-box testing, statement testing.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

The function has 17 statements. Together the tests below execute all of them:
17 / 17 = 100% statement coverage.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityStatementTest(unittest.TestCase):

    def test_low_both(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Statements: 13 new, 13 of 17 covered so far (76%)
        data = sample(
            traffic=[record("R1", "high")],
            incidents=[incident("N1"), incident("N2")],
        )
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")

    def test_resolved(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Statements: 1 new, 14 of 17 covered so far (82%)
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "none")

    def test_low(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Statements: 1 new, 15 of 17 covered so far (88%)
        data = sample(traffic=[], incidents=[incident("N1")])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")

    def test_medium(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Statements: 1 new, 16 of 17 covered so far (94%)
        data = sample(
            traffic=[], incidents=[incident("N1", severity="medium")]
        )
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_high_other(self):
        # Technique: statement testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Statements: 1 new, 17 of 17 covered so far (100%)
        data = sample(
            traffic=[],
            incidents=[incident("N1", severity="high"), incident("N2")],
        )
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "critical")


if __name__ == "__main__":
    unittest.main()
