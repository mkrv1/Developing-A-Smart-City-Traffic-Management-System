"""Black-box testing, equivalence partitioning.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

Every input is divided into classes whose values should all behave the same.
One value is tested from each class below.

Inputs and classes:
    Incident: active / resolved / unknown.
    Severity: low / medium / high.
    Latest traffic: high / other / none.
    Other active incident on the road: no / yes.
"""

import unittest

from testing_helpers import incident, record, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityEquivalencePartitioningTest(unittest.TestCase):

    def test_medium_only(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: valid, medium, traffic not high, alone
        data = sample()
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_high_and_traffic(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: valid, high, traffic high, alone
        data = sample()
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N2")
        self.assertEqual(result, "critical")

    def test_low_no_traffic(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: valid, low, no traffic data, alone
        data = sample()
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N4")
        self.assertEqual(result, "low")

    def test_resolved(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: valid, resolved
        data = sample()
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N3")
        self.assertEqual(result, "none")

    def test_unknown(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: invalid, unknown ID
        data = sample()
        # Expected: ValueError containing "does not exist"
        # Actual: ValueError: Incident N9 does not exist.
        with self.assertRaisesRegex(ValueError, "does not exist"):
            incident_priority(data, "N9")
        # Nothing was changed.
        self.assertEqual(data, sample())

    def test_other_resolved(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: valid, the other incident is resolved, so not counted
        data = sample(incidents=[incident("N1"), incident("N2", active=False)])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")

    def test_highest_score(self):
        # Technique: equivalence partitioning
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Class: valid, high, traffic high, another active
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
