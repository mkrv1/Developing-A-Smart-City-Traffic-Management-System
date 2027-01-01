"""White-box testing, condition testing.

Function: traffic_app.incidents.incident_priority
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] incident["active"]
    a=T: test_high_and_traffic
    a=F: test_resolved

Condition 2:
    [a] latest is not None
    [b] latest["level"] == "high"
    a=T b=T: test_high_and_traffic
    a=T b=F: test_other_resolved
    a=F b=T: impossible, latest is None, so it has no level
    a=F b=F: impossible, latest is None, so it has no level

Condition 3:
    [a] other["road_id"] == incident["road_id"]
    a=T: test_high_and_traffic
    a=F: test_high_and_traffic

Condition 4:
    [a] len(same_road) > 1
    a=T: test_low_other
    a=F: test_high_and_traffic

Condition 5:
    [a] score == 1
    a=T: test_other_resolved
    a=F: test_high_and_traffic

Condition 6:
    [a] score == 2
    a=T: test_low_other
    a=F: test_high_and_traffic

Condition 7:
    [a] score == 3
    a=T: test_high
    a=F: test_high_and_traffic
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.incidents import incident_priority


class IncidentPriorityConditionTest(unittest.TestCase):

    def test_high_and_traffic(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Conditions: 1: a=T; 2: a=T b=T; 3: a=F; 3: a=T; 4: a=F; 5: a=F; 6:
        #   a=F; 7: a=F
        data = sample()
        # Expected: "critical"
        # Actual: "critical"
        result = incident_priority(data, "N2")
        self.assertEqual(result, "critical")

    def test_low_other(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Conditions: 4: a=T; 6: a=T
        data = sample(traffic=[], incidents=[incident("N1"), incident("N2")])
        # Expected: "medium"
        # Actual: "medium"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "medium")

    def test_other_resolved(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Conditions: 2: a=T b=F; 5: a=T
        data = sample(incidents=[incident("N1"), incident("N2", active=False)])
        # Expected: "low"
        # Actual: "low"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "low")

    def test_resolved(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Conditions: 1: a=F
        data = sample(incidents=[incident("N1", active=False)])
        # Expected: "none"
        # Actual: "none"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "none")

    def test_high(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.incidents.incident_priority
        # Conditions: 7: a=T
        data = sample(traffic=[], incidents=[incident("N1", severity="high")])
        # Expected: "high"
        # Actual: "high"
        result = incident_priority(data, "N1")
        self.assertEqual(result, "high")


if __name__ == "__main__":
    unittest.main()
