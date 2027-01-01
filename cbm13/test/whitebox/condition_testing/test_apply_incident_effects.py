"""White-box testing, condition testing.

Function: traffic_app.traffic.apply_incident_effects
Tool: unittest, coverage.py

A condition with n simple conditions has 2^n combinations of true (T) and false
(F). Each possible combination is tested once.

Condition 1:
    [a] latest is None
    a=T: test_no_data
    a=F: test_medium_one_incident

Condition 2:
    [a] incident["road_id"] == road_id
    [b] incident["active"]
    a=T b=T: test_medium_one_incident
    a=T b=F: test_not_counted
    a=F b=T: test_medium_one_incident
    a=F b=F: test_medium_one_incident
"""

import unittest

from testing_helpers import incident, sample
from traffic_app.traffic import apply_incident_effects


class ApplyIncidentEffectsConditionTest(unittest.TestCase):

    def test_medium_one_incident(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Conditions: 1: a=F; 2: a=F b=F; 2: a=F b=T; 2: a=T b=T
        data = sample()
        # Expected: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        # Actual: {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 2, "extra": 1, "score": 3}
        )

    def test_no_data(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Conditions: 1: a=T
        data = sample(traffic=[], incidents=[])
        # Expected: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        # Actual: {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        result = apply_incident_effects(data, "R1")
        self.assertEqual(
            result, {"road_id": "R1", "base": 0, "extra": 0, "score": 0}
        )

    def test_not_counted(self):
        # Technique: condition testing
        # Tool: unittest, coverage.py
        # Function: traffic_app.traffic.apply_incident_effects
        # Conditions: 2: a=T b=F
        data = sample(incidents=[incident("N1", "R3", active=False)])
        # Expected: {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        # Actual: {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        result = apply_incident_effects(data, "R3")
        self.assertEqual(
            result, {"road_id": "R3", "base": 2, "extra": 0, "score": 2}
        )


if __name__ == "__main__":
    unittest.main()
